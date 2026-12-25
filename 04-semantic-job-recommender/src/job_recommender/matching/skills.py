"""Recognize skills and compare them with a job."""

from __future__ import annotations

import re

from job_recommender.errors import InvalidRequestError
from job_recommender.schemas import Job, SkillGap


def replace_aliases(text: str, skills: dict[str, dict]) -> str:
    """Replace every known skill name with its ID, so different wording can match."""
    ids = {alias.lower(): key for key, skill in skills.items() for alias in skill["aliases"]}
    # Longest first, so "scikit-learn" is found before any shorter name inside it.
    names = "|".join(re.escape(name) for name in sorted(ids, key=len, reverse=True))
    return re.sub(rf"(?<!\w)({names})(?!\w)", lambda m: ids[m.group(1)], text.lower())


def check_skills(chosen: list[str], skills: dict[str, dict]) -> None:
    """Stop if a skill is not in the list."""
    if unknown := sorted(set(chosen) - set(skills)):
        raise InvalidRequestError(f"Unknown skills: {', '.join(unknown)}")


def skill_gap(chosen: list[str], job: Job) -> SkillGap:
    """Split the job's skills into those the student listed and those to explore."""
    return SkillGap(
        matching=[skill for skill in job.skills if skill in chosen],
        missing=[skill for skill in job.skills if skill not in chosen],
    )
