"""Compare recommenders on the same labelled profiles.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def evaluate_recommenders(labels: pd.DataFrame, k: int) -> pd.DataFrame:
    """Return one row of measured metrics per method."""
    raise NotImplementedError("evaluate_recommenders is planned for Milestone C")
