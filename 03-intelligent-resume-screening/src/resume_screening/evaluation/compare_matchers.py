"""Compare matchers on the same labelled data.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def compare_matchers(labels: pd.DataFrame, k: int) -> pd.DataFrame:
    """Return one row of measured metrics per matcher."""
    raise NotImplementedError("compare_matchers is planned for Milestone C")
