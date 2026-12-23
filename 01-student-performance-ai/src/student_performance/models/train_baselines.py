"""Train the majority-class and Logistic Regression baselines.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def train_majority_baseline(features: pd.DataFrame, target: pd.Series) -> Any:
    """Fit a majority-class classifier."""
    raise NotImplementedError("train_majority_baseline is planned for Milestone B")


def train_logistic_regression(
    features: pd.DataFrame, target: pd.Series, params: dict[str, Any]
) -> Any:
    """Fit a Logistic Regression pipeline."""
    raise NotImplementedError("train_logistic_regression is planned for Milestone B")
