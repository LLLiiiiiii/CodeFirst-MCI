"""Compare selected Diff blocks with the full-Diff cascade on the same test set."""

import argparse
from copy import deepcopy
import json
import pickle

from mci_alignment_audit import trigger_block_ids
from mci_api_support import append_checkpoint, get_api_key, load_jsonl
from mci_deepseek_review_prompt import format_review_excerpts
from mci_io_utils import write_json, write_jsonl
from mci_metrics import LABELS, classification_metrics
from validate_minimal_method import OUT, runner, signature


OUTPUT = OUT / 'diff_excerpt_review'
CHECKPOINT = OUTPUT / 'responses.jsonl'
BASELINE = OUT / 'test_100.predictions.jsonl'
TOKEN_FIELDS = ('input_tokens', 'output_tokens')


def make_excerpt_case(case):
    request = deepcopy(case['request'])
    document = json.loads(request['messages'][1]['content'])
    pr, review = document['pr'], document['review']
    if set(pr) != {'title', 'description', 'files_changed', 'diff', 'diff_scope'}:
        raise ValueError('存档请求的PR输入字段与主实验不一致')
    wanted = set()
    for task in case['tasks']:
        evidence = task.get('evidence') or {}
        wanted.update(trigger_block_ids(evidence))
        wanted.update(evidence.get('required_block_ids') or [])
    selected = [block for block in case['source_blocks'] if block['id'] in wanted]
    if not selected or {block['id'] for block in selected} != wanted:
        raise ValueError(f"PR {case['id']} 的定位证据无法对应到原Diff")
    if any(ref['block'] not in wanted for ref in review['source_choices']['changed_lines']):
        raise ValueError(f"PR {case['id']} 存在片段之外的引用候选")

    evidence_index = [entry for entry in review['evidence_index'] if entry['id'] in wanted]
    block_ids = [block['id'] for block in selected]
    if [entry['id'] for entry in evidence_index] != block_ids:
        raise ValueError(f"PR {case['id']} 的原始证据索引与片段不一致")
    excerpts = format_review_excerpts(selected)
    pr.update(diff=excerpts, diff_scope='task-focused hunks; return uncertain if insufficient')
    review['evidence_index'] = evidence_index
    payload = json.dumps(document, ensure_ascii=False, separators=(',', ':'))
    if case['id'] in payload:
        raise ValueError(f"PR {case['id']} 的编号出现在片段复核输入中")
    request['messages'][1]['content'] = payload
    return {**case, 'request': request, 'request_key': signature(request),
            'supplied_diff': excerpts, 'evidence_index': evidence_index,
            'excerpt_block_ids': block_ids,
            'gate_context': {**case['gate_context'], 'full_diff_supplied': False}}


def prepare_experiment():
    with (OUT / 'prepared.pkl').open('rb') as stream:
        state = pickle.load(stream)
    group = state['groups']['test_100']
    baseline = load_jsonl(BASELINE)
    original = {case['id']: case for case in group['cases']}
    if len(baseline) != 100 or len(original) != 100 or {row['id'] for row in baseline} != original.keys():
        raise ValueError('片段复核须使用主实验相同的100条测试PR')
    cases = {}
    for row in baseline:
        case = original[row['id']]
        key = case['request_key']
        if (key != row['request_key'] or case['code_label'] != row['code_label']
                or bool(key) != row['review_requested'] or row['predicted_label'] not in LABELS):
            raise ValueError('原预测与主实验的存档请求不一致')
        if key:
            if signature(case['request']) != key or any(row.get(field) is None for field in TOKEN_FIELDS):
                raise ValueError('主实验缺少完整的原请求或Token记录')
            cases[row['id']] = make_excerpt_case(case)
    if len(cases) != 16 or len({case['request_key'] for case in cases.values()}) != len(cases):
        raise ValueError('片段复核须使用主实验16个不同的复核请求')

    plan = []
    for uid, case in cases.items():
        full = original[uid]
        plan.append({'id': uid, 'request_key': case['request_key'], 'original_request_key': full['request_key'],
                     'selected_block_ids': case['excerpt_block_ids'], 'full_block_count': len(full['source_blocks']),
                     'full_diff_chars': len(full['supplied_diff']), 'excerpt_diff_chars': len(case['supplied_diff'])})
    OUTPUT.mkdir(parents=True, exist_ok=True)
    write_json(OUTPUT / 'request_plan.json', {'fixed_thresholds': group['thresholds'], 'requests': plan})
    return state, baseline, cases, plan


def load_responses():
    if not CHECKPOINT.exists():
        return {}
    responses = load_jsonl(CHECKPOINT)
    by_key = {row['request_key']: row for row in responses}
    if len(by_key) != len(responses):
        raise ValueError('片段复核存档中存在重复请求')
    return by_key


def collect_responses(cases):
    from openai import APIError, OpenAI

    lock = OUTPUT / 'running.lock'
    try:
        with lock.open('x', encoding='utf-8'):
            pass
    except FileExistsError as exc:
        raise SystemExit('片段复核目录已加锁，请先确认是否有另一轮正在运行。') from exc
    try:
        responses = load_responses()
        missing = [case for case in cases.values() if case['request_key'] not in responses]
        if not missing:
            return responses
        try:
            key = get_api_key()
        except RuntimeError as exc:
            raise SystemExit(str(exc)) from None
        if not key:
            raise SystemExit('需要提供DeepSeek API密钥。')
        client = OpenAI(api_key=key, base_url='https://api.deepseek.com', max_retries=0, timeout=120,
                        default_headers=runner.API_DEFAULT_HEADERS)
        for i, case in enumerate(missing, 1):
            try:
                response = client.chat.completions.create(**case['request'])
            except APIError as exc:
                status = getattr(exc, 'status_code', None)
                raise SystemExit(f"DeepSeek请求中止（{type(exc).__name__}, HTTP状态 {status}）。已收到的回复已保存。") from None
            usage = response.usage
            row = {'id': case['id'], 'request_key': case['request_key'],
                   'response_id': response.id, 'raw_response': response.choices[0].message.content or '',
                   'finish_reason': response.choices[0].finish_reason,
                   'input_tokens': usage.prompt_tokens if usage else None,
                   'output_tokens': usage.completion_tokens if usage else None}
            append_checkpoint(CHECKPOINT, row)
            responses[case['request_key']] = row
            print(f'已保存片段复核回复 {i}/{len(missing)}', flush=True)
        return responses
    finally:
        lock.unlink()


def evaluate(state, baseline, cases, responses):
    rows = []
    for original in baseline:
        uid = original['id']
        case = cases.get(uid)
        if case is None:
            rows.append(original)
            continue
        response = responses[case['request_key']]
        if response['id'] != uid or any(response.get(field) is None for field in TOKEN_FIELDS):
            raise ValueError('片段复核的原始回复缺少匹配的样本或实测Token记录')
        row = {'id': uid, 'code_label': case['code_label'], 'predicted_label': case['code_label'],
               'original_predicted_label': original['predicted_label'], 'review_requested': True,
               'request_key': case['request_key'], **{field: response[field] for field in TOKEN_FIELDS}}
        try:
            parsed = runner.parse_task_verification(
                response['raw_response'], case['tasks'], state['records'][uid],
                supplied_diff=case['supplied_diff'], evidence_index=case['evidence_index'],
                source_blocks=case['source_blocks'], excerpt_block_ids=case['excerpt_block_ids'])
        except ValueError as exc:
            row.update(status='validation_fallback', validation_error=str(exc))
        else:
            decision = runner.fusion_decision(case['code_label'], {'tasks': parsed['tasks'], 'gate_context': case['gate_context']})
            row.update(status='completed', predicted_label=decision['label'], task_reviews=parsed['tasks'], fusion_gate=decision)
        rows.append(row)

    gold = [state['gold'][row['id']] for row in baseline]
    report = {'fixed_thresholds': state['groups']['test_100']['thresholds'],
              'changed_ids': [row['id'] for row, old in zip(rows, baseline) if row['predicted_label'] != old['predicted_label']]}
    for name, predictions in [('full_diff', baseline), ('diff_excerpts', rows)]:
        routed = [row for row in predictions if row['review_requested']]
        report[name] = {'review_requests': len(routed),
                        **{field: sum(row[field] for row in routed) for field in TOKEN_FIELDS},
                        'metrics': classification_metrics(gold, [row['predicted_label'] for row in predictions])}
    report['input_token_reduction'] = 1 - report['diff_excerpts']['input_tokens'] / report['full_diff']['input_tokens']
    write_jsonl(OUTPUT / 'test_100.predictions.jsonl', rows)
    write_json(OUTPUT / 'results.json', report)
    print(f"输入Token：{report['full_diff']['input_tokens']} → {report['diff_excerpts']['input_tokens']}，"
          f"减少 {report['input_token_reduction']:.2%}。")
    for name in ('full_diff', 'diff_excerpts'):
        metrics = report[name]['metrics']
        print(f"{name}: Accuracy={metrics['accuracy']:.1%}  Macro-F1={metrics['macro_f1']:.3f}  "
              f"Balanced Accuracy={metrics['balanced_accuracy']:.3f}")
    print(f'结果文件：{OUTPUT / "results.json"}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='发送尚无回复的片段复核请求')
    args = parser.parse_args()
    state, baseline, cases, plan = prepare_experiment()
    responses = load_responses()
    pending = sum(case['request_key'] not in responses for case in cases.values())
    print(f'已核对100条测试PR，16条使用Diff片段复核，待调用DeepSeek {pending}次。', flush=True)
    full_chars = sum(row['full_diff_chars'] for row in plan)
    excerpt_chars = sum(row['excerpt_diff_chars'] for row in plan)
    print(f'Diff字符数：{full_chars} → {excerpt_chars}。Token用量按API返回值统计。', flush=True)
    if pending:
        if not args.run:
            return
        responses = collect_responses(cases)
    evaluate(state, baseline, cases, responses)


if __name__ == '__main__':
    main()
