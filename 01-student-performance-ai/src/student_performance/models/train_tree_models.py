"""Train tree-based models.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def train_random_forest(features: pd.DataFrame, target: pd.Series, params: dict[str, Any]) -> Any:
    """Fit a Random Forest pipeline."""
    raise NotImplementedError("train_random_forest is planned for Milestone C")


def train_gradient_boosting(
    features: pd.DataFrame, target: pd.Series, params: dict[str, Any]
) -> Any:
    """Fit a gradient boosting pipeline."""
    raise NotImplementedError("train_gradient_boosting is planned for Milestone C")
