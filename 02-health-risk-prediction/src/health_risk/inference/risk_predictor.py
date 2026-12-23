"""Estimate risk with a saved model.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def predict_risk(features: pd.DataFrame, model_dir: Path) -> pd.DataFrame:
    """Return calibrated risk estimates with the required disclaimer."""
    raise NotImplementedError("predict_risk is planned for Milestone B")
