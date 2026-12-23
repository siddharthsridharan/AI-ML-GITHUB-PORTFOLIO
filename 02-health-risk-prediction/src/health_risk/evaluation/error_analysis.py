"""Examine missed cases and false alarms.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def summarize_errors(
    features: pd.DataFrame, actual: pd.Series, predicted: pd.Series
) -> pd.DataFrame:
    """Summarize false negatives and false positives."""
    raise NotImplementedError("summarize_errors is planned for Milestone C")
