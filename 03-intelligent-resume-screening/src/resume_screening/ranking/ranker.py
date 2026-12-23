"""Rank candidates for human review.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from resume_screening.schemas import JobDescription, MatchResult, ParsedResume


def rank_candidates(
    job: JobDescription, resumes: list[ParsedResume], matcher: str
) -> list[MatchResult]:
    """Return every candidate in ranked order; never drop anyone."""
    raise NotImplementedError("rank_candidates is planned for Milestone B")
