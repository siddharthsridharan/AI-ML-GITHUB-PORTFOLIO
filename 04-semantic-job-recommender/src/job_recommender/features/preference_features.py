"""Compare user preferences with job fields.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from job_recommender.schemas import Job, UserProfile


def preference_features(profile: UserProfile, job: Job) -> dict[str, float]:
    """Return skill, title, location and experience scores."""
    raise NotImplementedError("preference_features is planned for Milestone C")
