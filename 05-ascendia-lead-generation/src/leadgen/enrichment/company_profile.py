"""Combine details from permitted records.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from leadgen.schemas import CompanyRecord


def merge_records(records: list[CompanyRecord]) -> CompanyRecord:
    """Merge duplicates and prefer supported values."""
    raise NotImplementedError("merge_records is planned for Milestone C")
