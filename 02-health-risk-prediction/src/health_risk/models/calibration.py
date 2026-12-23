"""Calibrate predicted probabilities.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def calibrate_model(model: Any, features: pd.DataFrame, target: pd.Series) -> Any:
    """Calibrate a fitted model on data not used to train it."""
    raise NotImplementedError("calibrate_model is planned for Milestone C")
