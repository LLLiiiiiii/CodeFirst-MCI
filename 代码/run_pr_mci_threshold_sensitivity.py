"""Evaluate PR-MCI's frozen binary threshold and its ±0.05 perturbations."""

import argparse
import csv
import json
from pathlib import Path

from mci_metrics import binary_metrics

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scores', type=Path, default=DATA/'baselines/pr_mci_test_scores.csv')
    parser.add_argument('--threshold', type=float, default=0.59)
    parser.add_argument('--step', type=float, default=0.05)
    args = parser.parse_args()
    csv.field_size_limit(1024**3)
    ids = [r['id'] for r in read_csv(DATA/'pr_test_100_problem_type_stratified_v1_unlabeled.csv')]
    gold = {r['pr_id']: r['consensus_label'] for r in read_csv(DATA/'manual_annotations_validation.csv')}
    scores = {r['pr_id']: float(r['similarity_heuristic']) for r in read_csv(args.scores)}
    if len(ids) != 100 or len(set(ids)) != 100 or not set(ids) <= scores.keys():
        raise ValueError('Expected the 100 fixed test PRs and their PR-MCI scores.')
    results = []
    for threshold in (round(args.threshold-args.step, 10), args.threshold, round(args.threshold+args.step, 10)):
        if not 0 <= threshold <= 1:
            raise ValueError('Threshold perturbations must stay within [0, 1].')
        predictions = ['misaligned' if scores[uid] < threshold else 'aligned' for uid in ids]
        metrics = binary_metrics([gold[uid] for uid in ids], predictions)
        positive = metrics['per_class']['misaligned']
        results.append({'threshold': threshold, 'accuracy': metrics['accuracy'],
                        **{key: positive[key] for key in ('precision', 'recall', 'f1')}})
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
