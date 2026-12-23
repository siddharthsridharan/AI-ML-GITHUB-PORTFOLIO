"""Load the dataset for one condition.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_condition(condition: str, data_dir: Path) -> pd.DataFrame:
    """Read the raw data for the named condition."""
    raise NotImplementedError("load_condition is planned for Milestone B")
