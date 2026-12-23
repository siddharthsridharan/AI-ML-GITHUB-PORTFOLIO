"""TF-IDF and cosine similarity baseline.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from job_recommender.schemas import Job


def search_tfidf(query: str, jobs: list[Job], limit: int) -> list[tuple[str, float]]:
    """Return the best matching job IDs and scores."""
    raise NotImplementedError("search_tfidf is planned for Milestone B")
