"""Train the candidate models.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def train_models(
    features: pd.DataFrame, target: pd.Series, config: dict[str, Any]
) -> dict[str, Any]:
    """Fit each configured model on the same training data."""
    raise NotImplementedError("train_models is planned for Milestone B")
