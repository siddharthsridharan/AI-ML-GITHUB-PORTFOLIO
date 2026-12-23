"""Explain model features.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def explain_prediction(model: Any, row: pd.DataFrame) -> dict[str, float]:
    """Return feature contributions for one estimate."""
    raise NotImplementedError("explain_prediction is planned for Milestone C")
