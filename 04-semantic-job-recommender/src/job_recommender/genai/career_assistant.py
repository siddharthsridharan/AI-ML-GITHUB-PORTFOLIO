"""Summarize why a job matches.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from typing import Any

from job_recommender.schemas import Job, UserProfile


def summarize_match(profile: UserProfile, job: Job) -> dict[str, Any]:
    """Return a summary and the job fields it cites."""
    raise NotImplementedError("summarize_match is planned for Milestone D")
