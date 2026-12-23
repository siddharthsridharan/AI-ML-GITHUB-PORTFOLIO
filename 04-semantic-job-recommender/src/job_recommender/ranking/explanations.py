"""Explain recommendations from job fields.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from job_recommender.schemas import Job, UserProfile


def explain_recommendation(profile: UserProfile, job: Job) -> list[str]:
    """Return reasons that name the job fields used."""
    raise NotImplementedError("explain_recommendation is planned for Milestone C")
