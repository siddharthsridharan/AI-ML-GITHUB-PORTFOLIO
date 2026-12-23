"""Choose a decision threshold.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import numpy as np


def choose_threshold(actual: np.ndarray, probability: np.ndarray, minimum_recall: float) -> float:
    """Choose a threshold on validation data for a stated recall target."""
    raise NotImplementedError("choose_threshold is planned for Milestone C")
