"""Repeat the full-Diff DeepSeek reviews on a fixed test split."""

import argparse
from datetime import datetime, timezone
import json
import pickle
from pathlib import Path
from statistics import mean, stdev

from mci_api_support import append_checkpoint, get_api_key, load_jsonl
from mci_io_utils import load_records, scoring_view, sha256, write_json, write_jsonl
from mci_metrics import LABELS, classification_metrics
from validate_minimal_method import OUT, make_case, runner, signature


OUTPUT = OUT / 'review_repeatability'
METRICS = ('accuracy', 'macro_f1', 'balanced_accuracy')


def load_experiment():
    with (OUT / 'prepared.pkl').open('rb') as stream:
        state = pickle.load(stream)
    group = state['groups']['test_100']
    baseline = load_jsonl(OUT / 'test_100.predictions.jsonl')
    cases = {case['id']: case for case in group['cases']}
    routed = verify_review_cases(state['records'], baseline, cases, expected_count=16)
    return state, group, baseline, routed


def load_recalibrated_experiment():
    import run_recalibrated_test as calibrated

    result = json.loads((calibrated.OUTPUT / 'results.json').read_text(encoding='utf-8'))
    thresholds = calibrated.load_thresholds()
    input_file = calibrated.ablation.INPUT
    if result['thresholds'] != thresholds or result['input_sha256'] != sha256(input_file):
        raise ValueError('固定测试的阈值或输入文件与新阈值实验记录不一致。')
    full = next(config for config in result['configs'] if config['key'] == calibrated.BASELINE.key)
    if full['pending'] or full['records'] != 100:
        raise ValueError('新阈值实验的完整级联结果尚未跑齐。')

    records = {str(row['id']): scoring_view(row) for row in load_records(input_file)}
    baseline = load_jsonl(calibrated.OUTPUT / 'test_100.predictions.jsonl')
    if any(row['predicted_label'] not in LABELS for row in baseline):
        raise ValueError('新阈值实验存在缺失的最终标签。')
    scorer, router = calibrated.variant_components()
    scored = calibrated.score_cases(calibrated.BASELINE, records, thresholds, scorer, router)
    cases = {uid: make_case(record, scored[uid]) for uid, record in records.items()}
    routed = verify_review_cases(records, baseline, cases, expected_count=full['routed'])
    state = {'records': records, 'gold': calibrated.ablation.load_gold(records)}
    group = {'thresholds': thresholds, 'input_sha256': result['input_sha256']}
    return state, group, baseline, routed, calibrated.OUTPUT / 'review_repeatability'


def verify_review_cases(records, baseline, cases, *, expected_count):
    if len(cases) != 100 or len(baseline) != 100 or {row['id'] for row in baseline} != cases.keys():
        raise ValueError('预测记录的PR编号与固定测试集不一致。')
    routed = {}
    for row in baseline:
        case = cases[row['id']]
        key = case['request_key']
        if row['request_key'] != key or row['code_label'] != case['code_label'] or row['code_label'] not in LABELS:
            raise ValueError('代码初判或请求指纹与固定测试记录不一致。')
        if not key:
            continue
        request = case['request']
        pr = json.loads(request['messages'][1]['content'])['pr']
        if (signature(request) != key or set(pr) != {'title', 'description', 'files_changed', 'diff', 'diff_scope'}
                or pr['diff'] != records[case['id']]['diff'] or not case['gate_context']['full_diff_supplied']):
            raise ValueError(f"PR {case['id']} 的请求与固定测试的完整Diff请求不一致。")
        routed[case['id']] = case
    if not routed or len(routed) != expected_count or len({case['request_key'] for case in routed.values()}) != len(routed):
        raise ValueError(f'每轮应使用固定测试保存的{expected_count}个不同复核请求。')
    return routed


def round_responses(number, routed, *, output=None):
    path = (OUTPUT if output is None else output) / f'round_{number:02d}.responses.jsonl'
    rows = load_jsonl(path) if path.exists() else []
    responses = {row['id']: row for row in rows}
    if len(rows) != len(responses) or any(uid not in routed or reply['request_key'] != routed[uid]['request_key']
                                          for uid, reply in responses.items()):
        raise ValueError(f'第{number}轮的断点文件与当前请求不一致。')
    return path, responses


def request_rounds(round_count, routed, *, output=None, routes_by_round=None):
    from openai import APIError, OpenAI

    output = OUTPUT if output is None else output
    output.mkdir(parents=True, exist_ok=True)
    try:
        key = get_api_key()
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from None
    if not key:
        raise SystemExit('需要提供DeepSeek API密钥。')
    lock = output / 'running.lock'
    try:
        with lock.open('x', encoding='utf-8'):
            pass
    except FileExistsError as exc:
        raise SystemExit('重复复核目录正在使用，请先结束其他运行。') from exc
    try:
        client = OpenAI(api_key=key, base_url='https://api.deepseek.com', max_retries=0, timeout=120,
                        default_headers=runner.API_DEFAULT_HEADERS)
        for number in range(1, round_count + 1):
            cases = routed if routes_by_round is None else routes_by_round[number]
            path, saved = round_responses(number, cases, output=output)
            for uid, case in cases.items():
                if uid in saved:
                    continue
                try:
                    response = client.chat.completions.create(**case['request'])
                except APIError as exc:
                    status = getattr(exc, 'status_code', None)
                    raise SystemExit(f'第{number}轮请求中止（{type(exc).__name__}，HTTP状态 {status}）。已成功的请求可续跑。') from None
                choice = response.choices[0]
                usage = response.usage
                record = {'id': uid, 'request_key': case['request_key'], 'response_id': response.id,
                          'received_at_utc': datetime.now(timezone.utc).isoformat(),
                          'api_created_at': response.created, 'api_model': response.model,
                          'system_fingerprint': getattr(response, 'system_fingerprint', None),
                          'raw_response': choice.message.content or '', 'finish_reason': choice.finish_reason,
                          'input_tokens': usage.prompt_tokens if usage else None,
                          'output_tokens': usage.completion_tokens if usage else None}
                append_checkpoint(path, record)
                saved[uid] = record
                print(f'第{number}轮：已保存{len(saved)}/{len(cases)}份回复。', flush=True)
    finally:
        lock.unlink()


def evaluate_round(state, baseline, routed, responses):
    rows = []
    for original in baseline:
        uid = original['id']
        initial = original['code_label']
        row = {'id': uid, 'code_label': initial, 'predicted_label': initial, 'review_requested': uid in routed}
        if uid in routed:
            case = routed[uid]
            try:
                parsed = runner.parse_task_verification(
                    responses[uid]['raw_response'], case['tasks'], state['records'][uid],
                    supplied_diff=case['supplied_diff'], evidence_index=case['evidence_index'],
                    source_blocks=case['source_blocks'])
            except ValueError as exc:
                row.update(status='validation_fallback', validation_error=str(exc))
            else:
                decision = runner.fusion_decision(initial, {'tasks': parsed['tasks'], 'gate_context': case['gate_context']})
                row.update(status='completed', predicted_label=decision['label'], task_reviews=parsed['tasks'], fusion_gate=decision)
        else:
            row['status'] = 'code_only'
        rows.append(row)
    return rows


def summarize(round_count, state, group, baseline, routed, *, output=None, routes_by_round=None):
    output = OUTPUT if output is None else output
    rounds, labels_by_id = [], {row['id']: [] for row in baseline}
    original_labels = {row['id']: row['predicted_label'] for row in baseline}
    truth = [state['gold'][row['id']] for row in baseline]
    for number in range(1, round_count + 1):
        cases = routed if routes_by_round is None else routes_by_round[number]
        _, responses = round_responses(number, cases, output=output)
        if len(responses) != len(cases):
            raise ValueError(f'第{number}轮尚未收齐全部回复。')
        rows = evaluate_round(state, baseline, cases, responses)
        labels = [row['predicted_label'] for row in rows]
        scores = classification_metrics(truth, labels)
        changed_from_original = {}
        for row in rows:
            uid = row['id']
            label = row['predicted_label']
            labels_by_id[uid].append(label)
            if label != original_labels[uid]:
                changed_from_original[uid] = {'original': original_labels[uid], 'rerun': label}
        rounds.append({'round': number, 'review_calls': len(responses), 'metrics': scores,
                       'changed_from_original_count': len(changed_from_original),
                       'changed_from_original_by_pr': changed_from_original})
        write_jsonl(output / f'round_{number:02d}.predictions.jsonl', rows)
        print(f"第{number}轮  Accuracy={scores['accuracy']:.1%}  Macro-F1={scores['macro_f1']:.3f}  "
              f"Balanced Accuracy={scores['balanced_accuracy']:.3f}")
        print(f'与原实验标签不同的PR：{len(changed_from_original)}/{len(baseline)}。')
    changes = {uid: labels for uid, labels in labels_by_id.items() if len(set(labels)) > 1}
    statistics = {}
    for metric in METRICS:
        values = [round_data['metrics'][metric] for round_data in rounds]
        statistics[metric] = {'mean': mean(values), 'sample_std': stdev(values)}
    report = {'model': next(iter(routed.values()))['request']['model'],
              'thresholds': group['thresholds'], 'test_prs': len(baseline), 'reviewed_prs_per_round': len(routed),
              'review_calls_total': sum(row['review_calls'] for row in rounds),
              'rounds': rounds, 'metric_statistics': statistics,
              'inconsistent_label_count': len(changes), 'inconsistent_labels_by_pr': changes}
    if 'input_sha256' in group:
        report['input_sha256'] = group['input_sha256']
    path = output / f'results_{round_count}_rounds.json'
    write_json(path, report)
    print(f'最终标签在各轮间有变化的PR：{len(changes)}/{len(baseline)}。')
    print(f'结果文件：{path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rounds', type=int, default=3, help='要完成的总轮数，默认3轮')
    parser.add_argument('--recalibrated', action='store_true', help='使用0.24和0.44下完成的固定测试记录')
    parser.add_argument('--run', action='store_true', help='发出尚未完成的复核请求')
    parser.add_argument('--output-dir', type=Path, help='使用单独目录保存回复、逐轮预测和对照报告')
    args = parser.parse_args()
    if args.rounds < 2:
        parser.error('至少需要两轮才能计算样本标准差。')
    if args.recalibrated:
        state, group, baseline, routed, output = load_recalibrated_experiment()
    else:
        state, group, baseline, routed = load_experiment()
        output = OUTPUT
    if args.output_dir is not None:
        output = args.output_dir.resolve()
    pending = sum(len(routed) - len(round_responses(n, routed, output=output)[1])
                  for n in range(1, args.rounds + 1))
    print(f'{args.rounds}轮，每轮{len(routed)}个请求，尚需调用DeepSeek {pending}次。', flush=True)
    routes_by_round = None
    if pending:
        if not args.run:
            return
        if args.recalibrated:
            routes_by_round = {1: routed}
            for number in range(2, args.rounds + 1):
                print(f'正在重新计算第{number}轮的静态评分与转交任务。', flush=True)
                _, _, _, new_routes, _ = load_recalibrated_experiment()
                routes_by_round[number] = new_routes
        request_rounds(args.rounds, routed, output=output, routes_by_round=routes_by_round)
    summarize(args.rounds, state, group, baseline, routed, output=output, routes_by_round=routes_by_round)


if __name__ == '__main__':
    main()
