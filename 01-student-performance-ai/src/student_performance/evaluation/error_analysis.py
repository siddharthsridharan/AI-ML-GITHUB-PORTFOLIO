"""Examine incorrect predictions.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def summarize_errors(
    features: pd.DataFrame, actual: pd.Series, predicted: pd.Series
) -> pd.DataFrame:
    """Summarize where the model makes mistakes."""
    raise NotImplementedError("summarize_errors is planned for Milestone C")
