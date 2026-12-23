"""Check schema, missing values and plausible ranges.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

import pandas as pd


def validate_dataset(frame: pd.DataFrame, condition: str) -> list[str]:
    """Return a list of data problems; an empty list means valid."""
    raise NotImplementedError("validate_dataset is planned for Milestone B")
