"""Calculate risk-model metrics.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

import numpy as np


def risk_metrics(actual: np.ndarray, probability: np.ndarray, threshold: float) -> dict[str, float]:
    """Return recall, precision, F1, ROC-AUC, PR-AUC and Brier score."""
    raise NotImplementedError("risk_metrics is planned for Milestone B")
