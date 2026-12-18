"""Reconstruct exact existing review requests without calling an API."""
from pathlib import Path
import json

import run_rq3_ablation as experiment


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / 'outputs/minimal_method_revision'


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    records = {}
    for split in ('train_500', 'test_100'):
        path = ROOT / f'data/pr_{split}_problem_type_stratified_v1_unlabeled.csv'
        records.update({row['id']: row for row in experiment.load_records(path)})
    cache = {}
    baseline = {row['id']: row for row in experiment.load_jsonl(
        ROOT / 'outputs/rq3_ablation_test100/full.predictions.jsonl')}
    replies = experiment.load_jsonl(Path(str(experiment.HISTORICAL) + '.checkpoint.jsonl'))
    for row in replies:
        key = baseline[row['id']]['request_key']
        cache[key] = dict(request_key=key, raw_response=row['raw_response'],
                          source='main_exact_saved_request',
                          input_tokens=row.get('input_tokens'), output_tokens=row.get('output_tokens'))
    for fold in range(1, 6):
        folder = ROOT / f'outputs/repo_folds_round1/fold{fold}_cascade'
        manifest = json.loads((folder/'results.manifest.json').read_text(encoding='utf-8'))
        assert manifest['large_model'] == experiment.MODEL
        assert manifest['prompt_version'] == experiment.PROMPT_VERSION
        assert manifest['thinking'] == 'disabled'
        attempts = {row['audit_id']: row for row in experiment.load_jsonl(folder/'results.attempts.jsonl')
                    if row['status'] == 'received'}
        replies = experiment.load_jsonl(folder/'results.checkpoint.jsonl')
        for row in replies:
            record = records[row['id']]
            small = experiment.cascade._small_model_result(record, manifest['thresholds'])
            case = experiment.make_case(experiment.FULL, record, {'small': small})
            assert case['request_key'] is not None
            assert len(case['request']['messages'][1]['content']) == attempts[row['audit_id']]['input_characters']
            cache.setdefault(case['request_key'], dict(
                request_key=case['request_key'], raw_response=row['raw_response'],
                source=f'fold{fold}_exact_saved_request',
                input_tokens=row.get('input_tokens'), output_tokens=row.get('output_tokens')))
        print(f'Reconstructed fold {fold}: {len(replies)} requests', flush=True)
    for row in experiment.load_jsonl(ROOT/'outputs/rq3_ablation_test100/new_reviews.jsonl'):
        cache.setdefault(row['request_key'], row)
    experiment.save_predictions(OUTPUT/'review_cache.jsonl', list(cache.values()))
    print(f'Saved {len(cache)} exact cached requests; API calls 0', flush=True)


if __name__ == '__main__':
    main()
