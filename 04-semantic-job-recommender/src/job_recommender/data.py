"""Load the skill list and the fictional job postings."""

from __future__ import annotations

import json
from functools import lru_cache

from job_recommender.config import PROJECT_ROOT, load_config
from job_recommender.errors import NotFoundError
from job_recommender.schemas import Job


@lru_cache
def load_skills() -> dict[str, dict]:
    """Return every known skill, keyed by ID."""
    return load_config("skills")["skills"]


@lru_cache
def load_jobs() -> tuple[Job, ...]:
    """Return the sample jobs after checking their IDs and skills."""
    path = PROJECT_ROOT / load_config()["paths"]["jobs"]
    records = json.loads(path.read_text(encoding="utf-8"))["jobs"]
    jobs = tuple(Job.model_validate(record) for record in records)
    if len({job.id for job in jobs}) != len(jobs):
        raise ValueError("Each job needs a different ID")
    if unknown := {skill for job in jobs for skill in job.skills} - set(load_skills()):
        raise ValueError(f"Jobs use unknown skills: {sorted(unknown)}")
    return jobs


def get_job(job_id: str) -> Job:
    """Return one job."""
    for job in load_jobs():
        if job.id == job_id:
            return job
    raise NotFoundError("Job not found")
