"""Run the full recommendation workflow.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from job_recommender.schemas import Recommendation, UserProfile


def recommend(profile: UserProfile, top_k: int) -> list[Recommendation]:
    """Retrieve, rank and explain jobs for a profile."""
    raise NotImplementedError("recommend is planned for Milestone C")
