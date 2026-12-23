"""Create reproducible train, validation and test sets.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

import pandas as pd


def create_target(final_grade: pd.Series, thresholds: list[float]) -> pd.Series:
    """Convert final grades into the documented categories."""
    raise NotImplementedError("create_target is planned for Milestone B")


def split_data(
    frame: pd.DataFrame, target: pd.Series, seed: int
) -> dict[str, tuple[pd.DataFrame, pd.Series]]:
    """Return stratified splits keyed by split name."""
    raise NotImplementedError("split_data is planned for Milestone B")
