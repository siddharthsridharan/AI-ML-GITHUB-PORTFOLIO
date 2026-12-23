"""Explain match scores.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from resume_screening.schemas import MatchResult


def explain_match(result: MatchResult) -> list[str]:
    """Return reasons based on extracted evidence."""
    raise NotImplementedError("explain_match is planned for Milestone C")
