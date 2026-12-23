"""Common interface for all retrievers."""

from __future__ import annotations

from typing import Protocol

from job_recommender.schemas import Job


class Retriever(Protocol):
    """Find candidate jobs for a text query."""

    def fit(self, jobs: list[Job]) -> None:
        """Index the available jobs."""
        ...

    def search(self, query: str, limit: int) -> list[tuple[str, float]]:
        """Return (job ID, score) pairs, best first."""
        ...
