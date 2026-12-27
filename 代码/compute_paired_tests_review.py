"""Recompute the eight paired comparisons in v9 Table A2."""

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

    archived = ROOT / "data/baselines/v9"
    inputs = {
        "DeepSeek": "deepseek_direct_codefirst_definitions",
        "DeepSeekstatic": "static_evidence_direct",
        "Qwen": "qwen_direct_codefirst_definitions",
        "full_review": "localized_or_generic_full_review",
        "supervised": "supervised_baselines",
    }
    predictions = {}
    for name, directory in inputs.items():
        current = base / directory / "predictions.jsonl"
        rows = load_jsonl(current if current.is_file() else archived / (directory + ".jsonl"))
        mapping = {row["id"]: row for row in rows}
        if len(rows) != len(test_ids) or mapping.keys() != test_ids:
            raise ValueError(f"{name}: unexpected test IDs")
        predictions[name] = mapping
    full = predictions["full_review"]
    if any(row["selective_label"] != cascade_map[uid]["predicted_label"] for uid, row in full.items()):
        raise ValueError("Full-review comparison uses a different set of selective predictions.")

    ids = sorted(test_ids)
    actual = np.array([LABELS.index(annotations[uid]) for uid in ids])
    cascade = np.array([LABELS.index(cascade_map[uid]["predicted_label"]) for uid in ids])
    code = np.array([LABELS.index(cascade_map[uid]["code_label"]) for uid in ids])
    def compare(mapping, field):
        return paired_statistics(actual, cascade, np.array([LABELS.index(mapping[uid][field]) for uid in ids]))

    result = {
        "n": len(ids),
        "replicates": BOOTSTRAP_REPLICATES,
        "seed": SEED,
        "strata_sizes": {LABELS[i]: int((actual == i).sum()) for i in range(3)},
        "pairings": {
            "rule_checker": paired_statistics(actual, cascade, code),
            **{name: compare(predictions[name], "predicted_label") for name in inputs if name != "supervised"},
            **{name: compare(predictions["supervised"], name)
               for name in ("logistic_regression", "decision_tree", "lightgbm")},
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
