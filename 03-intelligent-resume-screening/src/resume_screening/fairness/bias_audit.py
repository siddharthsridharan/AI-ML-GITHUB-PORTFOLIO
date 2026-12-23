"""Audit rankings for bias.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import pandas as pd


def audit_rankings(results: pd.DataFrame, group_column: str) -> pd.DataFrame:
    """Compare outcomes by group on audit-only data."""
    raise NotImplementedError("audit_rankings is planned for Milestone C")
