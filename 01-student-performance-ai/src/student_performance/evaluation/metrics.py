"""Calculate classification metrics.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

import numpy as np


def classification_metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, float]:
    """Return macro and class-wise precision, recall and F1."""
    raise NotImplementedError("classification_metrics is planned for Milestone B")
