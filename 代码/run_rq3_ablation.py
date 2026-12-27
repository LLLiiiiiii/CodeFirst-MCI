"""Five-check ablations and common evaluation functions."""
from __future__ import annotations

from mci_method_config import ACTIVE_STATIC_INDICATORS, DISABLED_STATIC_INDICATORS
import csv
from dataclasses import dataclass, replace
from hashlib import sha256
import json
from pathlib import Path
import re
import run as cascade
from mci_deepseek_review_prompt import (
    SYSTEM_PROMPT_LABEL_ONLY, _unique_object, build_review_payload,
    parse_task_verification,
)
from mci_metrics import LABELS, classification_metrics


ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
INPUT = DATA / 'pr_test_100_problem_type_stratified_v1_unlabeled.csv'
GOLD = DATA / 'manual_annotations_validation.csv'
MODEL = 'deepseek-v4-pro'
INDICATORS = {
    'systematic_task_aggregation': '系统性任务聚合',
    'mechanical_or_derived_change': '机械或派生改动检查',
    'title_and_body_sufficiency': '标题和正文充分度检查',
    'evidence_and_language_quality': '证据和语言质量检查',
    'unmentioned_additional_changes': '未说明附加改动检查',
    'specific_fact_consistency': '具体事实一致性检查',
    'function_completeness_and_effect': '功能完整性与生效性检查',
    'major_scope_omission': '重大范围遗漏检查',
    'conditional_and_logical_scope': '条件和逻辑范围检查',
}


@dataclass(frozen=True)
class Variant:
    key: str
    label: str
    disabled_indicators: frozenset[str] = frozenset()
    disabled_threshold: str | None = None
    core_gate: bool = True
    verify_references: bool = True
    direct_label: bool = False
    review_all: bool = False
    disabled_thresholds: tuple[str, ...] = ()

    @property
    def changes_initial_stage(self):
        return bool(self.disabled_indicators or self.disabled_threshold
                    or self.disabled_thresholds or not self.core_gate)


FULL = Variant('full', '完整级联')
FULL_REVIEW = Variant('minimal_all_review', '全量复核', core_gate=False, review_all=True)
MINIMAL_ABLATIONS = [
    Variant('minimal_no_static', '全部五类静态检查', frozenset(ACTIVE_STATIC_INDICATORS)),
    Variant('minimal_no_coherence_threshold', '三源一致性阈值', disabled_threshold='coherence_pass_min'),
    Variant('minimal_no_coverage_threshold', '变更覆盖度阈值', disabled_threshold='coverage_pass_min'),
    *(Variant('minimal_no_' + key, INDICATORS[key], frozenset({key})) for key in ACTIVE_STATIC_INDICATORS),
    Variant('minimal_no_reference_validation', '引用校验', verify_references=False),
    Variant('minimal_model_label', '确定性融合', direct_label=True),
]
MINIMAL_ABLATIONS = [
    replace(v, disabled_indicators=v.disabled_indicators | DISABLED_STATIC_INDICATORS,
            core_gate=False, disabled_thresholds=('claim_pass_min',))
    for v in MINIMAL_ABLATIONS
]


def write_json(path, data):
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(path)


def save_predictions(path, rows):
    temporary = path.with_suffix(path.suffix + '.tmp')
    with temporary.open('w', encoding='utf-8') as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False) + '\n')
    temporary.replace(path)


def forced_review_packet(small):
    task_specs = (
        ('description_claim_fulfillment', 'Does the complete Diff fulfill the concrete claims in the title and body? Cite the edited code supporting any specific discrepancy. If the supplied patch cannot settle it, answer uncertain.'),
        ('overall_change_coverage', 'Does the description cover the material changes in the complete Diff? Identify a concrete material omission with changed code evidence, or answer uncertain when the evidence is insufficient.'),
    )
    tasks = [dict(indicator=indicator, question=question, evidence={}) for indicator, question in task_specs]
    return {
        'needs_semantic_review': True,
        'deepseek_review_packet': {
            'tasks': tasks,
            'provisional_evidence': {},
            'gate_context': {
                'expected_indicators': [task['indicator'] for task in tasks],
                'confirmed_omission': bool(small['omission_policy']['confirmed_issues']),
            },
        },
    }


DIRECT_INSTRUCTION = (
    'Answer the same local tasks and provide the same evidence fields. Also include a top-level '
    'JSON key "label" with your final classification of the whole PR. Use aligned when the '
    'stated main changes are fulfilled and material changes are covered, partial when the '
    'main work is fulfilled but material secondary changes or details differ or are omitted, '
    'and misaligned when the central claim is absent, opposed, or the main change is materially omitted.'
)


def make_case(variant, record, *, small):
    risk = small['semantic_review_risk']
    forced = variant.review_all and not risk['needs_semantic_review']
    if forced:
        risk = forced_review_packet(small)
    case = {'small': small, 'request_key': None, 'forced_review': forced}
    if not risk['needs_semantic_review']:
        return case

    packet = risk['deepseek_review_packet']
    payload, focused = build_review_payload(record, risk, evidence_mode='full', source_blocks=small['_source_blocks'])
    payload_doc = json.loads(payload)
    assert set(payload_doc['pr']) == {'title', 'description', 'files_changed', 'diff', 'diff_scope'}
    system = SYSTEM_PROMPT_LABEL_ONLY
    if variant.direct_label:
        system = system.replace(
            'You are a semantic-relation verifier, not a PR classifier. Answer only the listed task(s); never output aligned, partial, misaligned, severity, or core status.',
            'You are a PR consistency classifier and semantic-relation verifier. ' + DIRECT_INSTRUCTION,
        )
        payload_doc['review']['response_template']['label'] = 'aligned | partial | misaligned'
        payload = json.dumps(payload_doc, ensure_ascii=False, separators=(',', ':'))
    kwargs = {
        'model': MODEL, 'temperature': 0, 'stream': False,
        'max_tokens': cascade._review_output_tokens(payload_doc['review']['tasks']),
        'extra_body': {'thinking': {'type': 'disabled'}},
        'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': payload}],
    }
    fingerprint = sha256(json.dumps(kwargs, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()
    case.update(request_key=fingerprint, request=kwargs, tasks=packet['tasks'],
                diff=payload_doc['pr']['diff'], index=payload_doc['review']['evidence_index'],
                gate_context={**packet['gate_context'], 'full_diff_supplied': not focused})
    return case


def predict(variant, record, case, response, *, validator=parse_task_verification):
    initial = case['small']['predicted_label']
    if case['request_key'] is None:
        return initial, 'code_only'
    if response is None:
        return None, 'pending_api'
    if response.get('api_error'):
        return initial, 'api_failure_fallback'
    raw = response['raw_response']
    try:
        label = None
        if variant.direct_label:
            raw = re.sub(r'^```(?:json)?\s*|\s*```$', '', raw.strip(), flags=re.I)
            document = json.loads(raw, object_pairs_hook=_unique_object)
            if not isinstance(document, dict):
                raise ValueError('Expected JSON object')
            label = document.pop('label', None)
            if label not in LABELS:
                raise ValueError('Invalid PR label')
            raw = json.dumps(document, ensure_ascii=False)
        review = validator(raw, case['tasks'], record, supplied_diff=case['diff'],
                           evidence_index=case['index'], source_blocks=case['small']['_source_blocks'],
                           verify_reference_source=variant.verify_references)
    except ValueError:
        return initial, 'format_or_reference_fallback'
    if variant.direct_label:
        if all(task['relation_verified'] for task in review['tasks']):
            return label, 'verified_model_label'
        return initial, 'reference_fallback'
    final, _, _ = cascade._final_label(initial, {'tasks': review['tasks'], 'gate_context': case['gate_context']},
                                       'verified', True)
    return final, 'rule_fusion'


def load_gold(ids):
    with GOLD.open(encoding='utf-8-sig', newline='') as file:
        labels = {row['pr_id']: row['consensus_label'] for row in csv.DictReader(file)}
    return {pid: labels[pid] for pid in ids}


def summarize(variant, rows, gold, full_labels):
    code_metrics = classification_metrics([gold[row['id']] for row in rows], [row['code_label'] for row in rows])
    pending = sum(row['predicted_label'] is None for row in rows)
    reviewed = sum(row['review_requested'] for row in rows)
    report = dict(key=variant.key, label=variant.label, records=len(rows),
                  state='pending_api' if pending else 'complete', routed=reviewed, pending=pending,
                  initial_metrics=code_metrics,
                  from_previous_full_run=sum(row['response_source'] == 'existing_full_run' for row in rows),
                  fallbacks=sum(row['status'].endswith('_fallback') for row in rows))
    if variant.key.startswith(('combined_', 'minimal_')):
        report['disabled_components'] = {
            'static_indicators': sorted(variant.disabled_indicators),
            'thresholds': sorted(set(variant.disabled_thresholds)
                                 | ({variant.disabled_threshold} if variant.disabled_threshold else set())),
            'core_conflict_gate': not variant.core_gate,
        }
    if not pending:
        report['metrics'] = classification_metrics([gold[row['id']] for row in rows], [row['predicted_label'] for row in rows])
        report['relative_to_full'] = {
            'wrong_to_correct': sum(full_labels[row['id']] != gold[row['id']] == row['predicted_label'] for row in rows),
            'correct_to_wrong': sum(full_labels[row['id']] == gold[row['id']] != row['predicted_label'] for row in rows),
            'labels_changed': sum(full_labels[row['id']] != row['predicted_label'] for row in rows),
        }
    return report
