"""Combine text similarity and preferences.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from job_recommender.schemas import Job, Recommendation, UserProfile


def rank_jobs(
    profile: UserProfile, candidates: list[tuple[Job, float]], weights: dict[str, float]
) -> list[Recommendation]:
    """Rank jobs and keep each part of the score."""
    raise NotImplementedError("rank_jobs is planned for Milestone C")
