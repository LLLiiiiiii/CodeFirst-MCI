"""Compute paired tests for the review response (E1 = recalibrated_test100_024_044).

CodeFirst-MCI (cascade, full config) vs:
  - rule checker (code_label)
  - D  (definition-only direct LLM classification, archived as D0)
  - Dstatic (static-evidence-assisted direct classification)
  - supervised baselines and supervised initial classification with selective review
  - full review with localized questions and a generic fallback

For each pairing, on the same 100 test PRs:
  - exact two-sided McNemar p on the 2x2 correct/incorrect table
  - 95% paired stratified bootstrap CI (10,000 replicates, seed 42,
    percentile 2.5/97.5) for delta Acc, delta Macro-F1, delta partial-F1.
"""
import csv
import json
from math import comb
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LABELS = ("aligned", "partial", "misaligned")
PARTIAL = LABELS.index("partial")
BOOTSTRAP_REPLICATES = 10_000
SEED = 42
OUTPUT = ROOT / "outputs/recalibrated_test100_024_044/paired_tests_review.json"


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def scores(actual, predicted):
    """Return [accuracy, macro_f1, balanced_accuracy, per_class_f1(3,)]."""
    class_count = len(LABELS)
    matrix = np.bincount(
        actual * class_count + predicted, minlength=class_count**2
    ).reshape(class_count, class_count)
    true_positives = matrix.diagonal().astype(float)
    actual_totals = matrix.sum(axis=1).astype(float)
    predicted_totals = matrix.sum(axis=0).astype(float)
    denominator = actual_totals + predicted_totals
    with np.errstate(invalid="ignore", divide="ignore"):
        per_class_f1 = np.divide(2 * true_positives, denominator, where=denominator > 0)
        per_class_f1[denominator == 0] = 0.0
    return np.array([
        true_positives.sum() / matrix.sum(),
        per_class_f1.mean(),
        (true_positives / actual_totals).mean(),
        per_class_f1,
    ], dtype=object)


def exact_mcnemar_two_sided(improved, worsened):
    discordant = improved + worsened
    if discordant == 0:
        return 1.0
    return min(
        1.0,
        2 * sum(comb(discordant, i) for i in range(min(improved, worsened) + 1))
        / 2**discordant,
    )


def paired_statistics(actual, cascade, baseline):
    cascade_correct = cascade == actual
    baseline_correct = baseline == actual
    improved = int((~baseline_correct & cascade_correct).sum())
    worsened = int((baseline_correct & ~cascade_correct).sum())
    p_value = exact_mcnemar_two_sided(improved, worsened)

    strata = [np.flatnonzero(actual == label) for label in range(len(LABELS))]
    rng = np.random.default_rng(SEED)
    bootstrap = np.empty((BOOTSTRAP_REPLICATES, 2, 3))
    partial_f1 = np.empty((BOOTSTRAP_REPLICATES, 2))
    for repeat in range(BOOTSTRAP_REPLICATES):
        sample = np.concatenate(
            [rng.choice(stratum, size=len(stratum), replace=True) for stratum in strata]
        )
        base = scores(actual[sample], baseline[sample])
        casc = scores(actual[sample], cascade[sample])
        bootstrap[repeat, 0] = base[:3]
        bootstrap[repeat, 1] = casc[:3]
        partial_f1[repeat, 0] = base[3][PARTIAL]
        partial_f1[repeat, 1] = casc[3][PARTIAL]

    differences = bootstrap[:, 1] - bootstrap[:, 0]
    partial_differences = partial_f1[:, 1] - partial_f1[:, 0]

    def interval(values):
        return np.percentile(values, [2.5, 97.5]).tolist()

    return {
        "observed": {
            "acc": float(scores(actual, cascade)[0]),
            "baseline_acc": float(scores(actual, baseline)[0]),
            "macro_f1": float(scores(actual, cascade)[1]),
            "baseline_macro_f1": float(scores(actual, baseline)[1]),
            "partial_f1": float(scores(actual, cascade)[3][PARTIAL]),
            "baseline_partial_f1": float(scores(actual, baseline)[3][PARTIAL]),
        },
        "wrong_to_right": improved,
        "right_to_wrong": worsened,
        "mcnemar_exact_two_sided_p": p_value,
        "delta_acc_ci": interval(differences[:, 0]),
        "delta_macro_f1_ci": interval(differences[:, 1]),
        "delta_partial_f1_ci": interval(partial_differences),
    }


def main():
    csv.field_size_limit(16 * 1024 * 1024)
    with (ROOT / "data/manual_annotations_validation.csv").open(
        encoding="utf-8-sig", newline=""
    ) as f:
        annotations = {row["pr_id"]: row["consensus_label"] for row in csv.DictReader(f)}
    with (ROOT / "data/pr_test_100_problem_type_stratified_v1_unlabeled.csv").open(
        encoding="utf-8-sig", newline=""
    ) as f:
        test_ids = {row["id"] for row in csv.DictReader(f)}

    base = ROOT / "outputs/recalibrated_test100_024_044"
    cascade_rows = load_jsonl(base / "test_100.predictions.jsonl")
    assert {row["id"] for row in cascade_rows} == test_ids
    cascade_rows.sort(key=lambda row: row["id"])
    cascade_map = {row["id"]: row for row in cascade_rows}

    with (ROOT / "data/baselines/D0.csv").open(encoding="utf-8-sig", newline="") as f:
        d_rows = list(csv.DictReader(f))
    d_map = {row["id"]: row["predicted_label"] for row in d_rows}
    assert set(d_map) >= test_ids, set(test_ids) - set(d_map)

    dstatic_rows = load_jsonl(base / "static_evidence_direct/predictions.jsonl")
    dstatic_map = {row["id"]: row["predicted_label"] for row in dstatic_rows}
    assert set(dstatic_map) == test_ids

    full_rows = load_jsonl(base / "localized_or_generic_full_review/predictions.jsonl")
    full_map = {row["id"]: row["predicted_label"] for row in full_rows}
    assert set(full_map) == test_ids
    assert all(row["selective_label"] == cascade_map[row["id"]]["predicted_label"]
               for row in full_rows)

    supervised = {row["id"]: row for row in load_jsonl(base / "supervised_baselines/predictions.jsonl")}
    assert set(supervised) == test_ids
    supervised_methods = ("logistic_regression", "decision_tree", "lightgbm",
                          "supervised_selective_review")

    ids = sorted(test_ids)
    actual = np.array([LABELS.index(annotations[uid]) for uid in ids])
    cascade = np.array([LABELS.index(cascade_map[uid]["predicted_label"]) for uid in ids])
    code = np.array([LABELS.index(cascade_map[uid]["code_label"]) for uid in ids])
    d_labels = np.array([LABELS.index(d_map[uid]) for uid in ids])
    dstatic = np.array([LABELS.index(dstatic_map[uid]) for uid in ids])
    full = np.array([LABELS.index(full_map[uid]) for uid in ids])

    result = {
        "n": len(ids),
        "replicates": BOOTSTRAP_REPLICATES,
        "seed": SEED,
        "strata_sizes": {LABELS[i]: int((actual == i).sum()) for i in range(3)},
        "pairings": {
            "rule_checker": paired_statistics(actual, cascade, code),
            "D": paired_statistics(actual, cascade, d_labels),
            "Dstatic": paired_statistics(actual, cascade, dstatic),
            **{method: paired_statistics(actual, cascade, np.array([
                LABELS.index(supervised[uid][method]) for uid in ids
            ])) for method in supervised_methods},
            "full_review": paired_statistics(actual, cascade, full),
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
