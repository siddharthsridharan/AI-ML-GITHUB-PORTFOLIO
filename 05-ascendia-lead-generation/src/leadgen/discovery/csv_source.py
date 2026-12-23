"""Load supplied CSV files.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path

from leadgen.schemas import CompanyRecord


def load_csv(path: Path) -> list[CompanyRecord]:
    """Convert rows into validated company records."""
    raise NotImplementedError("load_csv is planned for Milestone B")
