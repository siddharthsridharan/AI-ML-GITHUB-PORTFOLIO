"""Measure how well predictions match the dataset labels."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import confusion_matrix, roc_auc_score

THRESHOLD = 0.5


def _ratio(part: int, whole: int) -> float:
    return part / whole if whole else 0.0


def evaluate(labels: np.ndarray, scores: np.ndarray) -> dict[str, float | int]:
    """Compare pneumonia scores with the labels at a fixed threshold."""
    predicted = scores >= THRESHOLD
    tn, fp, fn, tp = (int(n) for n in confusion_matrix(labels, predicted, labels=[0, 1]).ravel())
    sensitivity, specificity = _ratio(tp, tp + fn), _ratio(tn, tn + fp)
    values = {
        "balanced_accuracy": (sensitivity + specificity) / 2,
        "sensitivity": sensitivity,
        "specificity": specificity,
        "precision": _ratio(tp, tp + fp),
        "f1": _ratio(2 * tp, 2 * tp + fp + fn),
        "accuracy": (tp + tn) / len(labels),
        "roc_auc": float(roc_auc_score(labels, scores)),
    }
    counts = {
        "true_normal": tn,
        "false_alarms": fp,
        "missed_pneumonia": fn,
        "found_pneumonia": tp,
    }
    return {name: round(value, 4) for name, value in values.items()} | counts
