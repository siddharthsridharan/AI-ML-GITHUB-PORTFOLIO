"""Measure industry classification.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import numpy as np


def classification_metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, float]:
    """Return macro and class-wise metrics."""
    raise NotImplementedError("classification_metrics is planned for Milestone C")
