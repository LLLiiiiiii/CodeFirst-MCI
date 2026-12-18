"""Evaluate five-check RQ3 ablations and explicit reference configurations."""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass, replace
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

# Keep the experimental switches separate from the integrity-checked runtime
# used to produce the paper's original results.
sys.path.insert(0, str(Path(__file__).resolve().parent / 'rq3_runtime'))

import run as cascade
from mci_api_support import append_checkpoint, get_api_key, load_jsonl
from mci_deepseek_review_prompt import (
    PROMPT_VERSION, SYSTEM_PROMPT_LABEL_ONLY, _unique_object, build_review_payload,
    parse_task_verification,
)
from mci_io_utils import load_records, scoring_view, sha256 as file_sha256
from mci_metrics import LABELS, classification_metrics


ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
INPUT = DATA / 'pr_test_100_problem_type_stratified_v1_unlabeled.csv'
GOLD = DATA / 'manual_annotations_validation.csv'
HISTORICAL = ROOT / '新运行结果' / 'v18_claim_focus_v5_no_pr_id_predictions'
OUT = ROOT / 'outputs' / 'rq3_ablation_test100'
MODEL = 'deepseek-v4-pro'
FIXED = {'claim_pass_min': 0.12, 'coherence_pass_min': 0.19, 'coverage_pass_min': 0.45}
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
COMBINED_MINIMAL = Variant(
    'combined_minimal', '同时关闭七项组件',
    disabled_indicators=frozenset({
        'systematic_task_aggregation',
        'title_and_body_sufficiency',
        'evidence_and_language_quality',
        'major_scope_omission',
    }),
    core_gate=False,
    disabled_thresholds=('claim_pass_min', 'coherence_pass_min'),
)
VARIANTS = [
    Variant('no_static', '全部九类静态指标', frozenset(INDICATORS)),
    Variant('no_core_gate', '核心冲突硬门控', core_gate=False),
    Variant('no_claim_threshold', '声明兑现度阈值', disabled_threshold='claim_pass_min'),
    Variant('no_coherence_threshold', '三源一致性阈值', disabled_threshold='coherence_pass_min'),
    Variant('no_coverage_threshold', '变更覆盖度阈值', disabled_threshold='coverage_pass_min'),
    *(Variant('no_' + key, label, frozenset({key})) for key, label in INDICATORS.items()),
    Variant('no_reference_validation', '引用校验', verify_references=False),
    Variant('model_label', '确定性融合', direct_label=True),
    Variant('all_review', '选择性转交（全量复核）', review_all=True),
    COMBINED_MINIMAL,
    replace(
        COMBINED_MINIMAL, key='combined_keep_core',
        label='关闭七项后恢复核心冲突硬门控', core_gate=True,
    ),
    replace(
        COMBINED_MINIMAL, key='combined_keep_claim',
        label='关闭七项后恢复声明兑现度阈值',
        disabled_thresholds=('coherence_pass_min',),
    ),
    replace(
        COMBINED_MINIMAL, key='combined_keep_coherence',
        label='关闭七项后恢复三源一致性阈值',
        disabled_thresholds=('claim_pass_min',),
    ),
]

MINIMAL_ABLATION_KEYS = {
    'no_static',
    'no_coherence_threshold',
    'no_coverage_threshold',
    'no_mechanical_or_derived_change',
    'no_unmentioned_additional_changes',
    'no_specific_fact_consistency',
    'no_function_completeness_and_effect',
    'no_conditional_and_logical_scope',
    'no_reference_validation',
    'model_label',
    'all_review',
}
MINIMAL_ABLATIONS = [
    replace(
        variant,
        key='minimal_' + variant.key,
        label=('精简后：全部五类静态指标' if variant.key == 'no_static'
               else '精简后：' + variant.label),
        disabled_indicators=variant.disabled_indicators | COMBINED_MINIMAL.disabled_indicators,
        core_gate=False,
        disabled_thresholds=('claim_pass_min',),
    )
    for variant in VARIANTS if variant.key in MINIMAL_ABLATION_KEYS
]
VARIANTS.extend(MINIMAL_ABLATIONS)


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


def scoring_setup(variant, record, baseline):
    baseline_result = None if baseline is None else baseline['small']
    if baseline_result is None or variant.changes_initial_stage:
        thresholds = dict(FIXED)
        disabled_thresholds = set(variant.disabled_thresholds)
        if variant.disabled_threshold:
            disabled_thresholds.add(variant.disabled_threshold)
        for threshold in disabled_thresholds:
            # All scores are finite. A removed threshold never triggers a
            # failure branch in initial classification or coverage recovery.
            thresholds[threshold] = float('-inf')
        return cascade._small_model_result(
            record, thresholds, use_core_conflict=variant.core_gate,
            disabled_static_indicators=variant.disabled_indicators,
            source_blocks=None if baseline_result is None else baseline_result['_source_blocks'],
        )
    return baseline_result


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


def make_case(variant, record, baseline=None, *, small=None):
    if small is None:
        small = scoring_setup(variant, record, baseline)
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


def seed_history(records, cases):
    manifest = json.loads(HISTORICAL.with_suffix('.manifest.json').read_text(encoding='utf-8'))
    fixed_hashes = {'input': file_sha256(INPUT), 'thresholds': file_sha256(cascade.DEFAULT_THRESHOLDS)}
    if (manifest['prompt_version'] != PROMPT_VERSION or manifest['large_model'] != MODEL
            or manifest['input_sha256_after'] != fixed_hashes or manifest['thresholds'] != FIXED):
        raise ValueError('Historical input, model, prompt or threshold configuration differs')
    saved = {str(row['id']): row for row in load_jsonl(HISTORICAL.with_suffix('.jsonl'))}
    received = {row['audit_id']: row for row in load_jsonl(Path(str(HISTORICAL) + '.attempts.jsonl'))
                if row['status'] == 'received'}
    checkpoints = {str(row['id']): row for row in load_jsonl(Path(str(HISTORICAL) + '.checkpoint.jsonl'))
                   if 'raw_response' in row}
    assert set(saved) == set(cases) and len(saved) == 100
    assert {pid for pid, case in cases.items() if case['request_key']} == set(checkpoints)
    cache = {}
    for pid, record in records.items():
        small = cases[pid]['small']
        assert all(saved[pid][score] == small[score] for score in (
            'claim_fulfillment_score', 'change_coverage_score', 'tri_source_coherence_score'))
        assert saved[pid]['small_prediction'] == small['predicted_label']
        historical = checkpoints.get(pid)
        if historical is not None:
            attempt = received[historical['audit_id']]
            assert attempt['raw_response'] == historical['raw_response']
            assert attempt['input_characters'] == len(cases[pid]['request']['messages'][1]['content'])
            cache[cases[pid]['request_key']] = {**attempt, 'source': 'existing_full_run'}
        response = cache.get(cases[pid]['request_key'])
        assert predict(FULL, record, cases[pid], response)[0] == saved[pid]['predicted_label']
    return cache


def load_gold(ids):
    with GOLD.open(encoding='utf-8-sig', newline='') as file:
        labels = {row['pr_id']: row['consensus_label'] for row in csv.DictReader(file)}
    return {pid: labels[pid] for pid in ids}


def collect_case_rows(variant, records, cases, cache):
    rows = []
    for pid, record in records.items():
        case = cases[pid]
        key = case['request_key']
        response = cache.get(key)
        prediction, status = predict(variant, record, case, response)
        rows.append(dict(id=pid, code_label=case['small']['predicted_label'], predicted_label=prediction,
                         review_requested=key is not None, forced_review=case['forced_review'],
                         indicators=[task['indicator'] for task in case.get('tasks', [])],
                         request_key=key, response_source=response.get('source') if response else None,
                         status=status))
    return rows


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Submit only uncached DeepSeek requests')
    parser.add_argument('--variant', choices=[v.key for v in VARIANTS], action='append',
                        help='Limit to this configuration. Can be repeated.')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    records = {str(record['id']): scoring_view(record) for record in load_records(INPUT)}
    assert len(records) == 100
    print('Checking 100 saved code and cascade labels', flush=True)
    baseline = {pid: make_case(FULL, record) for pid, record in records.items()}
    cache = seed_history(records, baseline)
    cache_path = OUT / 'new_reviews.jsonl'
    if cache_path.is_file():
        cache.update({row['request_key']: row for row in load_jsonl(cache_path)})

    chosen = [v for v in VARIANTS if v.key in args.variant] if args.variant else [
        next(v for v in VARIANTS if v.key == 'combined_keep_coherence'), *MINIMAL_ABLATIONS]
    variant_rows = {FULL.key: collect_case_rows(FULL, records, baseline, cache)}
    client = None
    api_blocked = False
    api_block_reason = None
    new_calls = 0
    for variant in chosen:
        cases = {pid: make_case(variant, record, baseline[pid]) for pid, record in records.items()}
        missing = [case for case in cases.values() if case['request_key'] is not None and case['request_key'] not in cache]
        print(f'{variant.key}: {sum(case["request_key"] is not None for case in cases.values())} routed, {len(missing)} uncached', flush=True)
        if args.run:
            for case in missing:
                key = case['request_key']
                if key in cache or api_blocked:
                    continue
                if client is None:
                    from openai import OpenAI
                    client = OpenAI(api_key=get_api_key(), base_url='https://api.deepseek.com', max_retries=0,
                                    timeout=120, default_headers=cascade.API_DEFAULT_HEADERS)
                new_calls += 1
                try:
                    result = client.chat.completions.create(**case['request'])
                    choice = result.choices[0]
                    entry = dict(request_key=key, source='new_rq3_review', raw_response=choice.message.content or '',
                                 finish_reason=choice.finish_reason)
                except Exception as exc:
                    status = getattr(exc, 'status_code', None)
                    print(f'  request {new_calls}: {type(exc).__name__}, status={status}', flush=True)
                    if status in {401, 402, 403, 429} or status is None or status >= 500:
                        api_blocked = True
                        api_block_reason = {'status_code': status, 'error_type': type(exc).__name__,
                                            'variant': variant.key, 'request_number': new_calls}
                        continue
                    entry = dict(request_key=key, source='new_rq3_review', api_error=type(exc).__name__, status_code=status)
                append_checkpoint(cache_path, entry)
                cache[key] = entry
                print(f'  saved request {new_calls}', flush=True)
        variant_rows[variant.key] = collect_case_rows(variant, records, cases, cache)
        save_predictions(OUT / (variant.key + '.predictions.jsonl'), variant_rows[variant.key])

    # Test labels are opened after inference and the per-configuration exports.
    gold = load_gold(records)
    full_labels = {row['id']: row['predicted_label'] for row in variant_rows[FULL.key]}
    save_predictions(OUT / 'full.predictions.jsonl', variant_rows[FULL.key])
    reports = [summarize(v, variant_rows[v.key], gold, full_labels) for v in [FULL, *chosen]]
    old_path = OUT / 'results.json'
    old = json.loads(old_path.read_text(encoding='utf-8')) if args.variant and old_path.exists() else {}
    reports = {report['key']: report for report in old.get('configs', []) + reports}
    write_json(old_path, dict(model=MODEL, thresholds=FIXED, input_sha256=file_sha256(INPUT),
                              api_calls_this_run=new_calls, api_blocked=api_blocked,
                              api_block_reason=api_block_reason,
                              configs=[reports[v.key] for v in [FULL, *VARIANTS] if v.key in reports]))
    print(f'Results saved: {old_path}', flush=True)


if __name__ == '__main__':
    main()
