"""Apply user feedback to ranking.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from job_recommender.schemas import Recommendation


def apply_feedback(
    recommendations: list[Recommendation], feedback: dict[str, int]
) -> list[Recommendation]:
    """Adjust the ranking using earlier feedback."""
    raise NotImplementedError("apply_feedback is planned for Milestone D")
