"""Load the skill list and the fictional example."""

from __future__ import annotations

import json
from functools import lru_cache

from resume_screening.config import PROJECT_ROOT, load_config
from resume_screening.schemas import JobDescription, Resume


@lru_cache
def load_skills() -> dict[str, dict]:
    """Return every known skill, keyed by ID."""
    return load_config("skills")["skills"]


def load_sample() -> tuple[JobDescription, list[Resume]]:
    """Return the fictional job and resumes."""
    path = PROJECT_ROOT / load_config()["paths"]["sample"]
    data = json.loads(path.read_text(encoding="utf-8"))
    resumes = [Resume.model_validate(item) for item in data["resumes"]]
    return JobDescription.model_validate(data["job"]), resumes
