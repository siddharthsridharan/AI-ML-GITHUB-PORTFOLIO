"""Save evaluation figures.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np


def plot_confusion_matrix(actual: np.ndarray, predicted: np.ndarray, output: Path) -> Path:
    """Save a labelled confusion matrix."""
    raise NotImplementedError("plot_confusion_matrix is planned for Milestone B")
