"""Limit which companies need comparing.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from leadgen.schemas import CompanyRecord


def candidate_pairs(records: list[CompanyRecord]) -> list[tuple[int, int]]:
    """Return positions of records worth comparing."""
    raise NotImplementedError("candidate_pairs is planned for Milestone C")
