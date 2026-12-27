"""Review the fixed test set, using general questions when localization fails."""

import argparse
import json
from pathlib import Path

import run_recalibrated_test as experiment
from mci_claim_review_focus import retarget_coverage_question
from mci_metrics import LABELS, classification_metrics
from mci_method_config import ACTIVE_STATIC_INDICATORS
from mci_review_routing import _INDICATOR_DECISION_CRITERIA
from mci_review_value import local_review_options
from copy import deepcopy
from mci_review_cases import signature

FULL_REVIEW = experiment.ablation.FULL_REVIEW


OUTPUT = experiment.OUTPUT / 'localized_or_generic_full_review'
LOCALIZED_RUN = experiment.OUTPUT / 'all_localized_review'


def use_literal_evidence(case):
    request = deepcopy(case['request'])
    message = request['messages'][1]
    document = json.loads(message['content'])
    review = document['review']
    if review['source_choices']['changed_lines']:
        raise ValueError('通用核验请求的证据选项已变化。')
    for answer in review['response_template']['tasks']:
        del answer['evidence_ref']
        answer['evidence_block'] = '<copy the Diff block ID from evidence_index>'
        answer['evidence_quote'] = '<copy the exact changed code line(s) from that block>'
    review['response_contract'] = (
        'Return one answer per task. For a substantive answer copy the Diff block ID into '
        'evidence_block and the exact changed code from that block into evidence_quote. '
        'Use one supplied claim_ref or quote the original title/body in claim_quote. '
        'No changed-line references are offered here. Omit evidence_ref. '
        'If the supplied Diff cannot settle the question, answer uncertain and omit the evidence.'
    )
    message['content'] = json.dumps(document, ensure_ascii=False, separators=(',', ':'))
    return {**case, 'request': request, 'request_key': signature(request)}


def compare_labels(rows, gold, *, baseline):
    return {
        'labels_changed': sum(row['predicted_label'] != baseline[row['id']] for row in rows),
        'wrong_to_correct': sum(baseline[row['id']] != gold[row['id']] == row['predicted_label'] for row in rows),
        'correct_to_wrong': sum(baseline[row['id']] == gold[row['id']] != row['predicted_label'] for row in rows),
    }


def localized_options(record, small):
    checks = small['evidence']['v3_0_3_rule_checks']['static_subindicators']
    omission = small['omission_policy']
    reverse_codes = {c['code'] for c in omission.get('alignment_reverse_audit', {}).get('unresolved_concerns', [])}
    concerns = [{**c, 'reverse_audit': c['code'] in reverse_codes}
                for c in omission.get('unresolved_concerns', [])]
    tasks = checks['nine_indicator_code_checks']['unresolved_semantic_tasks']
    blocks = small['_source_blocks']
    options = sorted(local_review_options(record, tasks, concerns, blocks),
                     key=lambda option: -option['priority'])
    unique = {}
    for original in options:
        option = retarget_coverage_question(record, original, blocks)
        if option['task']['indicator'] not in ACTIVE_STATIC_INDICATORS:
            option = original
        task = option['task']
        if task['indicator'] in ACTIVE_STATIC_INDICATORS:
            key = (task['indicator'], task['question'], tuple(sorted(set(option['block_ids']))))
            unique.setdefault(key, option)
    return checks, list(unique.values())


def batches(options):
    """Retain the two-task request limit and avoid overlapping evidence in a pair."""
    queue = options.copy()
    while queue:
        first = queue.pop(0)
        partner = next((i for i, option in enumerate(queue)
                        if first['task']['indicator'] != option['task']['indicator']
                        and set(first['block_ids']).isdisjoint(option['block_ids'])), None)
        yield [first] if partner is None else [first, queue.pop(partner)]


def make_local_cases(record, small):
    checks, options = localized_options(record, small)
    scope = checks.get('unmentioned_secondary_change_gate') or {}
    for batch in batches(options):
        tasks = [{**option['task'], 'risk_signal_is_not_established_fact': True,
                  'decision_criteria': _INDICATOR_DECISION_CRITERIA.get(option['task']['indicator'], {})}
                 for option in batch]
        packet = {
            'tasks': tasks,
            'provisional_evidence': {
                'change_coverage_score': small['change_coverage_score'],
                'tri_source_coherence_score': small['tri_source_coherence_score'],
                'code_resolved_indicator_codes': list(checks.get('semantic_review_candidates', {}).get(
                    'code_resolved_indicator_codes', [])),
                'evidence_limitations': list(checks.get('evidence_limitations', [])),
            },
            'gate_context': {
                'expected_indicators': [task['indicator'] for task in tasks],
                'confirmed_omission': bool(small['omission_policy'].get('confirmed_issues')),
                'major_scope_candidate': bool(scope.get('scope_evidence_reliable')
                    and scope.get('unmentioned_substantive_effective_ratio', 0) >= 0.5
                    and scope.get('unmentioned_substantive_family_count', 0) >= 2),
            },
        }
        routed = {**small, 'semantic_review_risk': {
            'needs_semantic_review': True, 'deepseek_review_packet': packet}}
        case = experiment.ablation.make_case(experiment.BASELINE, record, small=routed)
        case['locations'] = [option['block_ids'] for option in batch]
        case['review_type'] = 'localized'
        yield case


def prepare():
    thresholds = experiment.load_thresholds()
    input_path = experiment.ablation.INPUT
    input_hash = experiment.sha256(input_path)
    archive = json.loads((experiment.OUTPUT / 'results.json').read_text(encoding='utf-8'))
    if archive['thresholds'] != thresholds or archive['input_sha256'] != input_hash:
        raise ValueError('测试集或阈值与固定划分实验存档不一致。')
    saved = {row['id']: row for row in experiment.load_jsonl(experiment.OUTPUT / 'test_100.predictions.jsonl')}
    records = {str(row['id']): experiment.scoring_view(row) for row in experiment.load_records(input_path)}
    if len(records) != 100 or records.keys() != saved.keys():
        raise ValueError('须使用固定测试集中的同一批 100 条 PR。')
    scorer, router = experiment.variant_components()
    scored = experiment.score_cases(experiment.BASELINE, records, thresholds, scorer, router)
    selected = {uid for uid, row in saved.items() if row['review_requested']}
    if len(selected) != 16:
        raise ValueError('实验存档应包含 16 条原先转交的 PR。')
    extra = {}
    for uid, record in records.items():
        small = scored[uid]
        normal = experiment.ablation.make_case(experiment.BASELINE, record, small=small)
        if small['predicted_label'] != saved[uid]['code_label'] or normal['request_key'] != saved[uid]['request_key']:
            raise ValueError(f'PR {uid} 与原始初判或转交记录不一致。')
        if uid not in selected:
            cases = list(make_local_cases(record, small))
            if not cases:
                generic = experiment.ablation.make_case(FULL_REVIEW, record, small=small)
                if not generic['forced_review']:
                    raise ValueError(f'PR {uid} 未生成预期的通用复核请求。')
                cases = [{**use_literal_evidence(generic), 'locations': [], 'review_type': 'generic'}]
            extra[uid] = cases
    return records, saved, extra, input_hash


def read_responses(checkpoint):
    cache = experiment.load_cache(checkpoint)
    for path in (LOCALIZED_RUN / 'responses.jsonl',
                 experiment.OUTPUT / 'new_reviews.jsonl',
                 experiment.OUTPUT / 'fresh_full_review' / 'responses.jsonl',
                 *sorted((experiment.OUTPUT / 'review_repeatability').glob('*responses.jsonl')),
                 *sorted((experiment.OUTPUT / 'repeatability_rerun_2').glob('*responses.jsonl'))):
        if path.is_file():
            for row in experiment.load_jsonl(path):
                if 'raw_response' in row:
                    cache.setdefault(row['request_key'], row)
    return cache


def export(output, records, saved, extra, responses, input_hash):
    gold = experiment.ablation.load_gold(records)
    rows = []
    for uid, record in records.items():
        previous = saved[uid]['predicted_label']
        cases = extra.get(uid, [])
        replies = [{'request_key': case['request_key'], 'review_type': case['review_type'],
                    'label': label, 'status': status}
                   for case in cases for label, status in [experiment.ablation.predict(
                       FULL_REVIEW if case['review_type'] == 'generic' else experiment.BASELINE,
                       record, case, responses.get(case['request_key']),
                       validator=experiment.validate_reply)]]
        final = previous
        if any(reply['label'] is None for reply in replies):
            final = None
        elif replies:
            # Apply existing fusion per batch. Keep the strongest confirmed
            # departure from the fixed initial label across independent batches.
            changes = {reply['label'] for reply in replies if reply['label'] != previous}
            if changes:
                final = next(label for label in reversed(LABELS) if label in changes)
        rows.append({'id': uid, 'gold_label': gold[uid], 'selective_label': previous,
                     'predicted_label': final, 'originally_routed': uid not in extra,
                     'additional_reviews': replies})
    pending = sum(row['predicted_label'] is None for row in rows)
    additional = [row for row in rows if not row['originally_routed']]
    report = {
        'input_sha256': input_hash,
        'originally_routed': len(records) - len(extra),
        'newly_routed': len(extra),
        'localized_prs': sum(cases[0]['review_type'] == 'localized' for cases in extra.values()),
        'generic_prs': sum(cases[0]['review_type'] == 'generic' for cases in extra.values()),
        'additional_requests': sum(map(len, extra.values())),
        'additional_questions': sum(len(case['tasks']) for cases in extra.values() for case in cases),
        'pending_prs': pending,
        'selective_metrics': classification_metrics([gold[uid] for uid in records],
                                                    [saved[uid]['predicted_label'] for uid in records]),
        'full_review_metrics': None if pending else classification_metrics(
            [row['gold_label'] for row in rows], [row['predicted_label'] for row in rows]),
        'additional_review_changes': None if pending else compare_labels(
            additional, gold, baseline={uid: row['predicted_label'] for uid, row in saved.items()}),
    }
    experiment.ablation.save_predictions(output / 'predictions.jsonl', rows)
    experiment.ablation.write_json(output / 'results.json', report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Submit missing full-review requests.')
    parser.add_argument('--output-dir', type=Path, default=OUTPUT)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    lock = args.output_dir / 'running.lock'
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise SystemExit(f'结果目录正在使用：{args.output_dir}') from None
    try:
        records, saved, extra, input_hash = prepare()
        checkpoint = args.output_dir / 'responses.jsonl'
        responses = read_responses(checkpoint)
        requests = {case['request_key']: case['request'] for cases in extra.values() for case in cases}
        missing = {key: request for key, request in requests.items() if key not in responses}
        plan = {uid: [{'request_key': case['request_key'], 'review_type': case['review_type'],
                       'block_ids': case['locations'],
                       'indicators': [task['indicator'] for task in case['tasks']],
                       'questions': [task['question'] for task in case['tasks']]}
                      for case in cases] for uid, cases in extra.items()}
        experiment.ablation.write_json(args.output_dir / 'request_plan.json', plan)
        localized = sum(cases[0]['review_type'] == 'localized' for cases in extra.values())
        print(f'原先未转交的 PR 中，{localized} 条按疑点复核，'
              f'{len(extra) - localized} 条按通用问题复核。'
              f'共 {len(requests)} 个不同请求，待发送 {len(missing)} 个。', flush=True)
        try:
            if args.run and missing:
                experiment.request_missing(missing, responses, checkpoint, source='all_localized_review')
        finally:
            export(args.output_dir, records, saved, extra, responses, input_hash)
    finally:
        lock.unlink()


if __name__ == '__main__':
    main()
