"""Handle class imbalance.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

import pandas as pd


def class_weights(target: pd.Series) -> dict[int, float]:
    """Calculate class weights from training labels."""
    raise NotImplementedError("class_weights is planned for Milestone B")
