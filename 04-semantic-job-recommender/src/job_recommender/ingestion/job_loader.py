"""Load the documented job dataset.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path

from job_recommender.schemas import Job


def load_jobs(path: Path) -> list[Job]:
    """Convert dataset rows into validated jobs."""
    raise NotImplementedError("load_jobs is planned for Milestone B")
