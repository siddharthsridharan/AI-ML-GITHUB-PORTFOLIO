"""Find records for the same company.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from leadgen.schemas import CompanyRecord


def match_score(first: CompanyRecord, second: CompanyRecord) -> float:
    """Return a similarity score from 0 to 1."""
    raise NotImplementedError("match_score is planned for Milestone C")


def group_duplicates(records: list[CompanyRecord], threshold: float) -> list[list[int]]:
    """Group likely duplicates for merging or review."""
    raise NotImplementedError("group_duplicates is planned for Milestone C")
