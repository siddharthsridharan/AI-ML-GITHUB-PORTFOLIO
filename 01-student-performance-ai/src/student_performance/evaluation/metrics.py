"""Calculate metrics for the group that may need support."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score


def support_metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, Any]:
    """Return precision, recall, F1 and the counts behind them."""
    tn, fp, fn, tp = confusion_matrix(actual, predicted, labels=[0, 1]).ravel()
    return {
        "precision": float(precision_score(actual, predicted, zero_division=0)),
        "recall": float(recall_score(actual, predicted, zero_division=0)),
        "f1": float(f1_score(actual, predicted, zero_division=0)),
        "students_flagged": int(tp + fp),
        "correctly_flagged": int(tp),
        "unnecessary_checks": int(fp),
        "missed": int(fn),
        "correctly_not_flagged": int(tn),
    }
