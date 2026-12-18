"""Prepare and evaluate the five-check method using exact request reuse."""
from __future__ import annotations

import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import pickle
from statistics import mean, stdev
from unittest.mock import patch

from openpyxl import load_workbook

import run as runner
from mci_calibration import search_thresholds
from mci_io_utils import load_records, scoring_view, write_json, write_jsonl
from mci_metrics import classification_metrics
from mci_api_support import get_api_key, append_checkpoint, load_jsonl


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'outputs/minimal_method_revision'
METRICS = ('accuracy', 'macro_f1', 'balanced_accuracy')


def signature(request):
    return sha256(json.dumps(request, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def make_case(record, small):
    case = {'id': record['id'], 'code_label': small['predicted_label'], 'request_key': None}
    risk = small['semantic_review_risk']
    if not risk['needs_semantic_review']:
        return case
    payload, focused = runner.build_review_payload(record, risk, evidence_mode='full', source_blocks=small['_source_blocks'])
    document = json.loads(payload)
    assert not focused and set(document['pr']) == {'title', 'description', 'files_changed', 'diff', 'diff_scope'}
    request = {
        'model': 'deepseek-v4-pro', 'temperature': 0, 'stream': False,
        'max_tokens': runner._review_output_tokens(document['review']['tasks']),
        'extra_body': {'thinking': {'type': 'disabled'}},
        'messages': [{'role': 'system', 'content': runner.SYSTEM_PROMPT_LABEL_ONLY}, {'role': 'user', 'content': payload}],
    }
    case.update(request_key=signature(request), request=request,
                tasks=risk['deepseek_review_packet']['tasks'], supplied_diff=document['pr']['diff'],
                evidence_index=document['review']['evidence_index'], source_blocks=small['_source_blocks'],
                gate_context=runner._gate_context(small, focused))
    return case


def prepare(*, include_test_set=True):
    OUT.mkdir(parents=True, exist_ok=True)
    records, split_ids = {}, {}
    for split in ('train_500', 'test_100'):
        rows = [scoring_view(row) for row in load_records(ROOT/f'data/pr_{split}_problem_type_stratified_v1_unlabeled.csv')]
        split_ids[split] = {row['id'] for row in rows}
        records.update({row['id']: row for row in rows})
    assert len(records) == 600 and split_ids['train_500'].isdisjoint(split_ids['test_100'])
    original_score = runner.score_record
    scores = {}

    def score_once(record, **kwargs):
        uid = record['id']
        if uid not in scores:
            scores[uid] = original_score(record, **kwargs)
        return dict(scores[uid])

    fixed = runner._load_thresholds(runner.DEFAULT_THRESHOLDS)
    fixed_small = {}
    with patch.object(runner, 'score_record', score_once):
        for index, (uid, record) in enumerate(records.items(), 1):
            fixed_small[uid] = runner._small_model_result(record, fixed)
            if index % 50 == 0:
                print(f'Five-check scoring {index}/600', flush=True)
        # Labels are joined after scoring and are never supplied to the scorer.
        with (ROOT/'data/manual_annotations_validation.csv').open(encoding='utf-8-sig', newline='') as stream:
            gold = {row['pr_id']: row['consensus_label'] for row in csv.DictReader(stream)}
        train_ids = sorted(split_ids['train_500'])
        train_thresholds, train_calibration = search_thresholds([scores[uid] for uid in train_ids], [gold[uid] for uid in train_ids])
        groups = {
            split: {'thresholds': {key: fixed[key] for key in ('coherence_pass_min', 'coverage_pass_min')},
                    'cases': [make_case(records[uid], fixed_small[uid]) for uid in sorted(ids)]}
            for split, ids in split_ids.items() if include_test_set and split == 'test_100'
        }
        assignment_path = ROOT/'outputs/repo_folds_round1/按仓库分组五折划分_第1套.xlsx'
        book = load_workbook(assignment_path, read_only=True, data_only=True)
        assignment = {str(row[0]): (row[1], row[3]) for row in list(book['PR分折明细'].values)[1:] if row[0] is not None}
        book.close()
        assert assignment.keys() == records.keys()
        for fold in range(1, 6):
            held_out = sorted(uid for uid in records if assignment[uid][1] == fold)
            calibration = sorted(records.keys() - set(held_out))
            assert not {assignment[uid][0] for uid in held_out} & {assignment[uid][0] for uid in calibration}
            thresholds, selection = search_thresholds([scores[uid] for uid in calibration], [gold[uid] for uid in calibration])
            cases = [make_case(records[uid], runner._small_model_result(records[uid], thresholds)) for uid in held_out]
            groups[f'fold{fold}'] = {'thresholds': thresholds, 'cases': cases,
                                    'training_n': len(calibration), 'held_out_n': len(held_out), 'repository_overlap': 0}
            print(f'Prepared fold {fold}: {thresholds}, {sum(c["request_key"] is not None for c in cases)} reviews', flush=True)
    state = {'records': records, 'gold': gold, 'groups': groups, 'train_recalibrated_thresholds': train_thresholds}
    with (OUT/'prepared.pkl').open('wb') as stream:
        pickle.dump(state, stream)
    write_json(OUT/'training_calibration.json', {'thresholds': train_thresholds, 'selection_metrics': train_calibration})
    evaluate(state)


def load_cache():
    cache = {row['request_key']: row for row in load_jsonl(OUT/'review_cache.jsonl')} if (OUT/'review_cache.jsonl').exists() else {}
    if (OUT/'new_reviews.jsonl').exists():
        cache.update({row['request_key']: row for row in load_jsonl(OUT/'new_reviews.jsonl')})
    return cache


def evaluate(state):
    cache = load_cache()
    weight_cache_path = ROOT/'outputs/weight_sensitivity/cascade_two_scenarios/new_responses.jsonl'
    weight_cache = {row['payload_sha256']: row for row in load_jsonl(weight_cache_path)
                    if row.get('status') == 'received'} if weight_cache_path.exists() else {}
    reports, missing = {}, {}
    for name, group in state['groups'].items():
        if name.startswith('train_'):
            continue
        rows = []
        for case in group['cases']:
            row = {'id': case['id'], 'code_label': case['code_label'], 'predicted_label': case['code_label'],
                   'review_requested': case['request_key'] is not None, 'request_key': case['request_key']}
            if case['request_key']:
                response = cache.get(case['request_key'])
                payload_key = sha256(case['request']['messages'][1]['content'].encode('utf-8')).hexdigest()
                if payload_key in weight_cache and (response is None or response.get('input_tokens') is None):
                    response = {**weight_cache[payload_key], 'source': 'exact_payload_weight_review'}
                if name == 'test_100' and response is not None and response.get('input_tokens') is None:
                    missing.setdefault(case['request_key'], case['request'])
                if response is None:
                    missing[case['request_key']] = case['request']
                    row.update(predicted_label=None, status='pending_api')
                elif response.get('api_error'):
                    row['status'] = 'api_failure_fallback'
                else:
                    try:
                        parsed = runner.parse_task_verification(response['raw_response'], case['tasks'], state['records'][case['id']],
                            supplied_diff=case['supplied_diff'], evidence_index=case['evidence_index'], source_blocks=case['source_blocks'])
                        decision = runner.fusion_decision(case['code_label'], {'tasks': parsed['tasks'], 'gate_context': case['gate_context']})
                        row.update(predicted_label=decision['label'], status='completed', task_reviews=parsed['tasks'], fusion_gate=decision)
                        row.update(input_tokens=response.get('input_tokens'), output_tokens=response.get('output_tokens'))
                    except ValueError as exc:
                        row.update(status='validation_fallback', validation_error=str(exc))
            else:
                row['status'] = 'code_only'
            rows.append(row)
        truth = [state['gold'][row['id']] for row in rows]
        pending = sum(row['predicted_label'] is None for row in rows)
        report = {key: value for key, value in group.items() if key != 'cases'}
        report.update(records=len(rows), routed=sum(row['review_requested'] for row in rows), pending=pending,
                      code_only=classification_metrics(truth, [row['code_label'] for row in rows]))
        if not pending:
            report['cascade'] = classification_metrics(truth, [row['predicted_label'] for row in rows])
            report['wrong_to_correct'] = sum(row['code_label'] != state['gold'][row['id']] == row['predicted_label'] for row in rows)
            report['correct_to_wrong'] = sum(row['code_label'] == state['gold'][row['id']] != row['predicted_label'] for row in rows)
        reports[name] = report
        write_jsonl(OUT/f'{name}.predictions.jsonl', rows)
    folds = [reports[f'fold{i}'] for i in range(1, 6)]
    reports['fold_mean_std'] = {method: {metric: {'mean': mean(f[method][metric] for f in folds),
        'sample_std': stdev(f[method][metric] for f in folds)} for metric in METRICS}
        for method in ('code_only', 'cascade') if all(method in f for f in folds)}
    for method, field in [('code_only', 'code_label'), ('cascade', 'predicted_label')]:
        rows = [row for fold in range(1, 6) for row in load_jsonl(OUT/f'fold{fold}.predictions.jsonl')]
        assert len(rows) == len({row['id'] for row in rows}) == 600
        if all(row[field] is not None for row in rows):
            reports[f'fold_aggregate_{method}'] = classification_metrics([state['gold'][row['id']] for row in rows], [row[field] for row in rows])
    write_json(OUT/'results.json', {'method_version': runner.METHOD_VERSION, 'fixed_thresholds': {'coherence_pass_min': 0.19, 'coverage_pass_min': 0.45},
        'groups': reports, 'uncached_requests': len(missing), 'train_recalibrated_thresholds': state['train_recalibrated_thresholds']})
    write_jsonl(OUT/'pending_requests.jsonl', [{'request_key': key, 'request': value} for key, value in missing.items()])
    print(f'Saved results; {len(missing)} exact requests need new responses', flush=True)


def run_pending_reviews():
    pending = load_jsonl(OUT/'pending_requests.jsonl')
    if not pending:
        return
    from openai import OpenAI
    client = OpenAI(api_key=get_api_key(), base_url='https://api.deepseek.com', max_retries=0, timeout=120,
                    default_headers=runner.API_DEFAULT_HEADERS)
    for row in pending:
        saved = load_cache().get(row['request_key'])
        if saved is not None and saved.get('input_tokens') is not None:
            continue
        response = client.chat.completions.create(**row['request'])
        append_checkpoint(OUT/'new_reviews.jsonl', {'request_key': row['request_key'], 'raw_response': response.choices[0].message.content or '',
            'source': 'minimal_method_new_request', 'input_tokens': response.usage.prompt_tokens, 'output_tokens': response.usage.completion_tokens})
        print('Saved one review', flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=('prepare', 'evaluate', 'run'))
    args = parser.parse_args()
    if args.stage == 'prepare':
        prepare()
        return
    with (OUT/'prepared.pkl').open('rb') as stream:
        state = pickle.load(stream)
    if args.stage == 'run':
        run_pending_reviews()
    evaluate(state)


if __name__ == '__main__':
    main()
