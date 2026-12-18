"""Rerun all 100 full-review requests on the recalibrated test set."""

import argparse
from copy import deepcopy
import json

import run_recalibrated_test as experiment
from mci_metrics import LABELS, classification_metrics
from validate_minimal_method import signature


OUTPUT = experiment.OUTPUT / 'fresh_full_review'
VARIANT = next(v for v in experiment.ablation.MINIMAL_ABLATIONS if v.key == 'minimal_all_review')
SOURCE = 'fresh_full_review'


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


def prepare_cases():
    thresholds = experiment.load_thresholds()
    archived = json.loads((experiment.OUTPUT / 'results.json').read_text(encoding='utf-8'))
    input_file = experiment.ablation.INPUT
    input_sha256 = experiment.sha256(input_file)
    if archived['thresholds'] != thresholds or archived['input_sha256'] != input_sha256:
        raise ValueError('测试集或阈值与上一轮实验记录不一致。')
    selected = {row['id']: row for row in experiment.load_jsonl(experiment.OUTPUT / 'test_100.predictions.jsonl')}
    records = {str(row['id']): experiment.scoring_view(row) for row in experiment.load_records(input_file)}
    if len(records) != 100 or selected.keys() != records.keys():
        raise ValueError('本轮实验须覆盖同一批 100 条测试 PR。')

    scorer, router = experiment.variant_components()
    scored = experiment.score_cases(experiment.BASELINE, records, thresholds, scorer, router)
    cases = {}
    for uid, record in records.items():
        case = experiment.ablation.make_case(VARIANT, record, small=scored[uid])
        saved = selected[uid]
        if (case['small']['predicted_label'] != saved['code_label']
                or case['forced_review'] == saved['review_requested']
                or (saved['review_requested'] and case['request_key'] != saved['request_key'])):
            raise ValueError(f'PR {uid} 的代码初判或原复核请求与实验记录不一致。')
        cases[uid] = use_literal_evidence(case) if case['forced_review'] else case

    entries = {case['request_key']: {'id': uid, 'previously_selected': not case['forced_review']}
               for uid, case in cases.items()}
    selected_count = sum(item['previously_selected'] for item in entries.values())
    if None in entries or len(entries) != 100 or selected_count != 16:
        raise ValueError('本轮必须包含原先选中的 16 条和额外的 84 条，共 100 个不同请求。')
    plan = {'thresholds': thresholds, 'input_sha256': input_sha256,
            'previously_selected': selected_count, 'extra': len(entries) - selected_count,
            'extra_review_evidence': 'Diff block ID and verbatim changed lines',
            'requests': entries}
    return plan, records, cases


def compare_labels(rows, gold, *, baseline):
    return {
        'labels_changed': sum(row['predicted_label'] != baseline[row['id']] for row in rows),
        'wrong_to_correct': sum(baseline[row['id']] != gold[row['id']] == row['predicted_label'] for row in rows),
        'correct_to_wrong': sum(baseline[row['id']] == gold[row['id']] != row['predicted_label'] for row in rows),
    }


def evaluate(plan, records, cases, responses):
    full = []
    selective = {}
    for uid, case in cases.items():
        reply = responses[case['request_key']]
        initial = case['small']['predicted_label']
        label, status = experiment.ablation.predict(
            VARIANT, records[uid], case, reply, validator=experiment.validate_reply,
        )
        if label not in LABELS:
            raise ValueError(f'PR {uid} 缺少最终预测标签。')
        selective[uid] = initial if case['forced_review'] else label
        full.append({'id': uid, 'code_label': initial, 'predicted_label': label,
                     'selective_label': selective[uid], 'request_key': case['request_key'],
                     'response_id': reply['response_id'], 'extra_review': case['forced_review'], 'status': status})

    gold = experiment.ablation.load_gold(records)
    extra = [row for row in full if row['extra_review']]
    truth = [gold[row['id']] for row in full]
    comparison = compare_labels(extra, gold, baseline=selective)
    missed = [{**row, 'gold_label': gold[row['id']]} for row in extra if row['code_label'] != gold[row['id']]]
    report = {'thresholds': plan['thresholds'], 'input_sha256': plan['input_sha256'],
              'fresh_calls': len(responses), 'fresh_previously_selected': plan['previously_selected'],
              'fresh_extra': plan['extra'],
              'selective_metrics': classification_metrics(truth, [row['selective_label'] for row in full]),
              'full_metrics': classification_metrics(truth, [row['predicted_label'] for row in full]),
              'extra_review_changes': comparison, 'previously_missed_errors': missed}
    experiment.ablation.save_predictions(OUTPUT / 'predictions.jsonl', full)
    experiment.ablation.write_json(OUTPUT / 'results.json', report)
    print(f"额外复核纠正 {comparison['wrong_to_correct']} 条误判，"
          f"将 {comparison['correct_to_wrong']} 条原本判对的 PR 改错。", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='发送本批次尚未完成的 DeepSeek 请求')
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    lock = OUTPUT / 'running.lock'
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise SystemExit(f'全量复核正在运行。{lock}') from None
    try:
        plan, records, cases = prepare_cases()
        experiment.ablation.write_json(OUTPUT / 'request_plan.json', plan)
        checkpoint = OUTPUT / 'responses.jsonl'
        rows = experiment.load_jsonl(checkpoint) if checkpoint.is_file() else []
        responses = {row['request_key']: row for row in rows}
        if (len(responses) != len(rows) or responses.keys() - plan['requests'].keys()
                or any(row.get('source') != SOURCE or not row.get('response_id') for row in rows)):
            raise ValueError('本轮断点与请求清单不一致。')
        missing = {case['request_key']: case['request'] for case in cases.values()
                   if case['request_key'] not in responses}
        print(f'全量复核共 100 条，原先选中的 16 条和额外的 84 条均纳入。'
              f'本轮已收到 {len(responses)} 条回复，待发 {len(missing)} 条。', flush=True)
        if missing:
            if not args.run:
                return
            try:
                experiment.request_missing(missing, responses, checkpoint, source=SOURCE)
            except RuntimeError as error:
                raise SystemExit(str(error)) from None
        evaluate(plan, records, cases, responses)
        print(OUTPUT / 'results.json', flush=True)
    finally:
        lock.unlink()


if __name__ == '__main__':
    main()
