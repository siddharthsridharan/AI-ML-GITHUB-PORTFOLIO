"""Compare results across groups.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def subgroup_metrics(actual: pd.Series, probability: pd.Series, groups: pd.Series) -> pd.DataFrame:
    """Return metrics and sample size for each group."""
    raise NotImplementedError("subgroup_metrics is planned for Milestone C")
