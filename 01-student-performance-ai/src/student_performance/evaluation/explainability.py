"""Explain model behaviour.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def permutation_importance_table(
    model: Any, features: pd.DataFrame, target: pd.Series
) -> pd.DataFrame:
    """Rank features by permutation importance."""
    raise NotImplementedError("permutation_importance_table is planned for Milestone C")


def explain_prediction(model: Any, row: pd.DataFrame) -> dict[str, float]:
    """Return feature contributions for one prediction."""
    raise NotImplementedError("explain_prediction is planned for Milestone C")
