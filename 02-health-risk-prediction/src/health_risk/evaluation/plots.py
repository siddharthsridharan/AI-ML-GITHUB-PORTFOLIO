"""Save evaluation figures.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np


def plot_calibration_curve(actual: np.ndarray, probability: np.ndarray, output: Path) -> Path:
    """Save a calibration curve."""
    raise NotImplementedError("plot_calibration_curve is planned for Milestone C")
