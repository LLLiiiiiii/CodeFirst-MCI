"""Independent, stage-specific threshold calibration for deterministic MCI v3."""

from __future__ import annotations

from collections import defaultdict
import random
from statistics import fmean, pstdev
from typing import Iterable

from mci_metrics import LABELS, classification_metrics


def predict_label(
    score: dict,
    claim_pass_min: float,
    coherence_pass_min: float,
    coverage_pass_min: float,
    *,
    use_core_conflict: bool = True,
) -> str:
    classification_gate = score.get("classification_gate") or {}
    gate_decision = classification_gate.get("decision", "none")
    if gate_decision == "misaligned":
        return "misaligned"
    if use_core_conflict and score.get("core_conflict"):
        return "misaligned"
    if float(score["claim_fulfillment_score"]) < claim_pass_min:
        return "misaligned"
    if float(score["tri_source_coherence_score"]) < coherence_pass_min:
        return "misaligned"
    if float(score["change_coverage_score"]) < coverage_pass_min:
        return "partial"
    if gate_decision == "partial":
        return "partial"
    return "aligned"


def _binary_metrics(truth: list[bool], predicted: list[bool]) -> dict[str, float | int]:
    tp = sum(actual and guess for actual, guess in zip(truth, predicted))
    fp = sum(not actual and guess for actual, guess in zip(truth, predicted))
    fn = sum(actual and not guess for actual, guess in zip(truth, predicted))
    tn = len(truth) - tp - fp - fn
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "tp": tp,
    }


def _grid(step: float) -> list[float]:
    return [round(index * step, 10) for index in range(round(1.0 / step) + 1)]


def search_semantic_thresholds(
    scores: list[dict], labels: list[str], step: float = 0.01
) -> tuple[float, float, dict]:
    """Tune only for misaligned-vs-rest, never for global three-class Macro-F1."""
    truth = [label == "misaligned" for label in labels]
    best = None
    for claim_threshold in _grid(step):
        for coherence_threshold in _grid(step):
            predicted = [
                (score.get("classification_gate") or {}).get("decision") == "misaligned"
                or
                bool(score.get("core_conflict"))
                or float(score["claim_fulfillment_score"]) < claim_threshold
                or float(score["tri_source_coherence_score"]) < coherence_threshold
                for score in scores
            ]
            metrics = _binary_metrics(truth, predicted)
            objective = (
                metrics["f1"],
                metrics["precision"],
                metrics["recall"],
                claim_threshold + coherence_threshold,
                min(claim_threshold, coherence_threshold),
            )
            if best is None or objective > best[0]:
                best = (objective, claim_threshold, coherence_threshold, metrics)
    assert best is not None
    return best[1], best[2], best[3]


def search_coverage_threshold(
    scores: list[dict], labels: list[str], step: float = 0.01
) -> tuple[float, dict]:
    """Tune aligned-vs-partial only; true misaligned records are out of scope."""
    pairs = [
        (score, label)
        for score, label in zip(scores, labels)
        if label in {"aligned", "partial"}
    ]
    if not pairs:
        raise ValueError("coverage calibration requires aligned and partial records")
    best = None
    for threshold in _grid(step):
        truth = [label for _, label in pairs]
        predicted = [
            "partial"
            if (score.get("classification_gate") or {}).get("decision") in {"partial", "misaligned"}
            else (
                "aligned"
                if float(score["change_coverage_score"]) >= threshold
                else "partial"
            )
            for score, _ in pairs
        ]
        metrics = classification_metrics(truth, predicted, labels=("aligned", "partial"))
        objective = (metrics["macro_f1"], metrics["balanced_accuracy"], metrics["accuracy"], -threshold)
        if best is None or objective > best[0]:
            best = (objective, threshold, metrics)
    assert best is not None
    return best[1], best[2]


def search_thresholds(
    scores: list[dict], labels: list[str], step: float = 0.01
) -> tuple[dict[str, float], dict]:
    claim, coherence, semantic_metrics = search_semantic_thresholds(scores, labels, step)
    coverage, coverage_metrics = search_coverage_threshold(scores, labels, step)
    thresholds = {
        "claim_pass_min": claim,
        "coherence_pass_min": coherence,
        "coverage_pass_min": coverage,
    }
    predictions = [predict_label(score, claim, coherence, coverage) for score in scores]
    return thresholds, {
        "semantic_gate_binary_metrics": semantic_metrics,
        "coverage_gate_binary_metrics": coverage_metrics,
        "three_class_metrics": classification_metrics(labels, predictions),
    }


def _stratified_folds(labels: Iterable[str], n_splits: int, seed: int) -> list[list[int]]:
    groups: dict[str, list[int]] = defaultdict(list)
    for index, label in enumerate(labels):
        groups[label].append(index)
    if any(len(groups[label]) < n_splits for label in LABELS):
        raise ValueError("each label needs at least n_splits records")
    rng = random.Random(seed)
    folds: list[list[int]] = [[] for _ in range(n_splits)]
    for label in LABELS:
        indices = groups[label][:]
        rng.shuffle(indices)
        for position, index in enumerate(indices):
            folds[position % n_splits].append(index)
    return folds


def _stability(values: list[float]) -> dict:
    return {
        "values": values,
        "min": min(values),
        "max": max(values),
        "mean": fmean(values),
        "population_std": pstdev(values),
        "range": max(values) - min(values),
    }


def cross_validate_thresholds(
    scores: list[dict],
    labels: list[str],
    n_splits: int = 5,
    step: float = 0.01,
    seed: int = 20260822,
) -> dict:
    folds = _stratified_folds(labels, n_splits, seed)
    all_indices = set(range(len(labels)))
    out_of_fold: list[str | None] = [None] * len(labels)
    fold_results: list[dict] = []
    for number, test_indices in enumerate(folds, 1):
        train_indices = sorted(all_indices - set(test_indices))
        thresholds, train_metrics = search_thresholds(
            [scores[i] for i in train_indices],
            [labels[i] for i in train_indices],
            step,
        )
        values = (
            thresholds["claim_pass_min"],
            thresholds["coherence_pass_min"],
            thresholds["coverage_pass_min"],
        )
        predictions = [predict_label(scores[i], *values) for i in test_indices]
        for index, prediction in zip(test_indices, predictions):
            out_of_fold[index] = prediction
        fold_results.append(
            {
                "fold": number,
                "train_n": len(train_indices),
                "test_n": len(test_indices),
                "thresholds": thresholds,
                "train_gate_metrics": train_metrics,
                "test_three_class_metrics": classification_metrics(
                    [labels[i] for i in test_indices], predictions
                ),
            }
        )
    predictions = [str(value) for value in out_of_fold]
    keys = ("claim_pass_min", "coherence_pass_min", "coverage_pass_min")
    return {
        "n_splits": n_splits,
        "random_seed": seed,
        "threshold_strategy": "semantic binary gate, then aligned-vs-partial coverage gate",
        "folds": fold_results,
        "out_of_fold_metrics": classification_metrics(labels, predictions),
        "out_of_fold_predictions": predictions,
        "threshold_stability": {
            key: _stability([fold["thresholds"][key] for fold in fold_results])
            for key in keys
        },
    }
