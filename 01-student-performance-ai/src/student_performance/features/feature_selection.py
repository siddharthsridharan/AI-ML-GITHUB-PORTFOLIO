"""Select useful features.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def select_features(features: pd.DataFrame, target: pd.Series, max_features: int) -> list[str]:
    """Choose feature names using training data only."""
    raise NotImplementedError("select_features is planned for Milestone C")
