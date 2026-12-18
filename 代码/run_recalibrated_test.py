"""Rerun the fixed test split with the two thresholds calibrated on all 500 training PRs."""

import argparse
from dataclasses import replace
from functools import partial
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

import compute_paper_statistics as paper_stats
from mci_api_support import append_checkpoint, get_api_key, load_jsonl
from mci_io_utils import load_records, scoring_view, sha256
from mci_method_config import DISABLED_STATIC_INDICATORS, THRESHOLD_KEYS
from rq3_runtime import mci_deepseek_review_prompt as ablation_prompt
from rq3_runtime import mci_review_evidence_refs as ablation_refs
from run_claim_score_ablation import variant_components
from run_diff_excerpt_review import make_excerpt_case
from validate_minimal_method import OUT as ARCHIVE, runner

# The historical ablation runner prepends its runtime directory. The imports
# above select the current runtime for this experiment and its case builder.
with patch.object(sys, 'path', sys.path.copy()):
    import run_rq3_ablation as ablation


CALIBRATION = ARCHIVE / 'stratified_train500_fivefold_seed42.json'
OUTPUT = ARCHIVE.parent / 'recalibrated_test100_024_044'
BASELINE = replace(ablation.FULL, core_gate=False)
EXCERPT = replace(BASELINE, key='diff_excerpt', label='Diff 片段复核')


def load_thresholds():
    report = json.loads(CALIBRATION.read_text(encoding='utf-8'))
    source = ablation.ROOT / report['training_input']
    if sha256(source) != report['training_sha256']:
        raise ValueError('训练数据与阈值校准记录不一致。')
    return {key: report['full_training_recalibration'][key] for key in THRESHOLD_KEYS}


def score_cases(variant, records, thresholds, scorer, router):
    disabled = DISABLED_STATIC_INDICATORS | variant.disabled_indicators
    active_thresholds = {**thresholds, **{key: float('-inf') for key in variant.disabled_thresholds
                                        if key in thresholds}}
    if variant.disabled_threshold in thresholds:
        active_thresholds[variant.disabled_threshold] = float('-inf')
    with patch.object(runner, 'score_record', partial(scorer, disabled_static_indicators=disabled)), \
            patch.object(runner, 'build_semantic_review_risk', partial(router, disabled_static_indicators=disabled)):
        return {uid: runner._small_model_result(record, active_thresholds) for uid, record in records.items()}


def excerpt_cases(cases):
    for uid, full in cases.items():
        if full['request_key'] is None:
            yield uid, full
            continue
        excerpt = make_excerpt_case({**full, 'id': uid, 'source_blocks': full['small']['_source_blocks']})
        yield uid, {**excerpt, 'diff': excerpt['supplied_diff'], 'index': excerpt['evidence_index']}


def validate_reply(content, tasks, record, *, verify_reference_source, excerpt_block_ids=None, **kwargs):
    if verify_reference_source:
        return runner.parse_task_verification(content, tasks, record, excerpt_block_ids=excerpt_block_ids, **kwargs)
    with patch.object(ablation_prompt, 'resolve_references', ablation_refs.resolve_references):
        return ablation_prompt.parse_task_verification(content, tasks, record, verify_reference_source=False, **kwargs)


def load_cache(checkpoint):
    sources = (
        ARCHIVE / 'review_cache.jsonl',
        ARCHIVE / 'new_reviews.jsonl',
        ablation.OUT / 'new_reviews.jsonl',
        ARCHIVE / 'without_claim_score/round_01.responses.jsonl',
        ARCHIVE / 'diff_excerpt_review/responses.jsonl',
        checkpoint,
    )
    return {row['request_key']: row for path in sources if path.is_file() for row in load_jsonl(path)
            if 'raw_response' in row}


def request_missing(cases, cache, checkpoint, *, source='recalibrated_test'):
    from openai import APIError, OpenAI

    client = OpenAI(api_key=get_api_key(), base_url='https://api.deepseek.com', max_retries=0,
                    timeout=120, default_headers=runner.API_DEFAULT_HEADERS)
    for number, (key, request) in enumerate(cases.items(), 1):
        try:
            response = client.chat.completions.create(**request)
        except APIError as error:
            raise SystemExit(f'复核请求中止（{type(error).__name__}，HTTP {getattr(error, "status_code", None)}）。'
                             '已保存的回复可用同一命令续跑。') from None
        choice, usage = response.choices[0], response.usage
        row = {'request_key': key, 'raw_response': choice.message.content or '',
               'response_id': response.id, 'finish_reason': choice.finish_reason, 'source': source,
               'input_tokens': usage.prompt_tokens if usage else None,
               'output_tokens': usage.completion_tokens if usage else None}
        append_checkpoint(checkpoint, row)
        cache[key] = row
        print(f'已保存 {number}/{len(cases)} 条新回复。', flush=True)


def export_results(configurations, records, cache, thresholds):
    gold = ablation.load_gold(records)
    reports = []
    full_labels = {}
    for variant, cases in configurations:
        rows = []
        for uid, case in cases.items():
            response = cache.get(case['request_key'])
            validator = partial(validate_reply, excerpt_block_ids=case.get('excerpt_block_ids'))
            label, status = ablation.predict(variant, records[uid], case, response, validator=validator)
            rows.append({'id': uid, 'code_label': case['small']['predicted_label'], 'predicted_label': label,
                         'request_key': case['request_key'], 'review_requested': case['request_key'] is not None,
                         'forced_review': case['forced_review'], 'status': status,
                         'response_source': response.get('source') if response else None,
                         'input_tokens': response.get('input_tokens') if response else None,
                         'output_tokens': response.get('output_tokens') if response else None})
        if variant == BASELINE:
            full_labels = {row['id']: row['predicted_label'] for row in rows}
        report = ablation.summarize(variant, rows, gold, full_labels)
        if None in full_labels.values():
            report.pop('relative_to_full', None)
        tokens = [row['input_tokens'] for row in rows if row['review_requested']]
        report['input_tokens'] = sum(tokens) if all(value is not None for value in tokens) else None
        reports.append(report)
        filename = 'test_100' if variant == BASELINE else variant.key
        ablation.save_predictions(OUTPUT / f'{filename}.predictions.jsonl', rows)
        print(f'{filename}: {report["routed"]} 条复核，{report["pending"]} 条待补。', flush=True)

    ablation.write_json(OUTPUT / 'results.json', {'thresholds': thresholds, 'input_sha256': sha256(ablation.INPUT),
                                                  'configs': reports})
    if reports[0]['pending'] == 0:
        with patch.object(paper_stats, 'OUTPUT', OUTPUT):
            paper_stats.calculate()
        subprocess.run([sys.executable, '-X', 'utf8', str(ablation.ROOT / 'tmp/rq1_binary_results_current.py'),
                        '--predictions', str(OUTPUT / 'test_100.predictions.jsonl'),
                        '--output', str(OUTPUT / 'rq1_binary_results.json')], check=True)


def run_experiment(use_api):
    thresholds = load_thresholds()
    records = {str(row['id']): scoring_view(row) for row in load_records(ablation.INPUT)}
    if len(records) != 100:
        raise ValueError('固定测试集的 PR 数量与记录不一致。')

    scorer, router = variant_components()
    print(f'使用新阈值 {thresholds} 重新计算测试集。', flush=True)
    initial = score_cases(BASELINE, records, thresholds, scorer, router)
    baseline_cases = {uid: ablation.make_case(BASELINE, records[uid], small=small) for uid, small in initial.items()}
    configurations = [(BASELINE, baseline_cases), (EXCERPT, dict(excerpt_cases(baseline_cases)))]
    for variant in ablation.MINIMAL_ABLATIONS:
        print(f'准备 {variant.key}', flush=True)
        predictions = score_cases(variant, records, thresholds, scorer, router) if variant.changes_initial_stage and (
            variant.disabled_indicators - DISABLED_STATIC_INDICATORS or variant.disabled_threshold in thresholds
        ) else initial
        cases = {uid: ablation.make_case(variant, records[uid], small=small) for uid, small in predictions.items()}
        configurations.append((variant, cases))

    checkpoint = OUTPUT / 'new_reviews.jsonl'
    cache = load_cache(checkpoint)
    missing = {case['request_key']: case['request'] for _, cases in configurations for case in cases.values()
               if case['request_key'] and case['request_key'] not in cache}
    print(f'有 {len(missing)} 个不同的复核请求缺少已保存回复。', flush=True)
    if use_api and missing:
        request_missing(missing, cache, checkpoint)
    export_results(configurations, records, cache, thresholds)
    print(f'结果目录 {OUTPUT}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Submit missing review requests to DeepSeek')
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    lock = OUTPUT / 'running.lock'
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise SystemExit(f'结果目录正在使用，请先确认其他运行是否已结束。{lock}') from None
    try:
        run_experiment(args.run)
    finally:
        lock.unlink()


if __name__ == '__main__':
    main()
