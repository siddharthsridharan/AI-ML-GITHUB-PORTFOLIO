"""Predict with a saved model.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def predict(features: pd.DataFrame, model_dir: Path) -> pd.DataFrame:
    """Return categories and probabilities."""
    raise NotImplementedError("predict is planned for Milestone B")
