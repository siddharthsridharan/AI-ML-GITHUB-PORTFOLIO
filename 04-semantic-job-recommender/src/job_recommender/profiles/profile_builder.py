"""Turn a user profile into a search query.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from job_recommender.schemas import UserProfile


def build_query(profile: UserProfile) -> str:
    """Combine skills, titles and summary into query text."""
    raise NotImplementedError("build_query is planned for Milestone B")
