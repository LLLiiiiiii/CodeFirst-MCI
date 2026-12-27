"""Dependency-free classification metrics used by the experiment scripts."""

from __future__ import annotations

from typing import Iterable


LABELS = ("aligned", "partial", "misaligned")


def classification_metrics(y_true: Iterable[str], y_pred: Iterable[str], labels=LABELS) -> dict:
    truth, pred = list(y_true), list(y_pred)
    if len(truth) != len(pred) or not truth:
        raise ValueError("y_true and y_pred must be non-empty and have equal length")
    per_class = {}
    matrix = []
    for actual in labels:
        matrix.append([sum(t == actual and p == guessed for t, p in zip(truth, pred)) for guessed in labels])
    for label in labels:
        tp = sum(t == label and p == label for t, p in zip(truth, pred))
        fp = sum(t != label and p == label for t, p in zip(truth, pred))
        fn = sum(t == label and p != label for t, p in zip(truth, pred))
        support = sum(t == label for t in truth)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class[label] = {
            "precision": precision, "recall": recall, "f1": f1, "support": support,
        }
    accuracy = sum(t == p for t, p in zip(truth, pred)) / len(truth)
    macro_f1 = sum(per_class[label]["f1"] for label in labels) / len(labels)
    balanced_accuracy = sum(per_class[label]["recall"] for label in labels) / len(labels)
    weighted_f1 = sum(per_class[label]["f1"] * per_class[label]["support"] for label in labels) / len(truth)
    return {
        "n": len(truth), "accuracy": accuracy, "balanced_accuracy": balanced_accuracy,
        "macro_f1": macro_f1, "weighted_f1": weighted_f1,
        "labels": list(labels), "confusion_matrix": matrix, "per_class": per_class,
    }


def binary_metrics(y_true: Iterable[str], y_pred: Iterable[str]) -> dict:
    """Legacy comparison: aligned/partial -> aligned, misaligned -> misaligned."""
    collapse = lambda value: "misaligned" if value == "misaligned" else "aligned"
    return classification_metrics(
        [collapse(x) for x in y_true], [collapse(x) for x in y_pred],
        labels=("aligned", "misaligned"),
    )
