"""Data structures shared across the project."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    """Refuse unknown fields, so personal details are not accepted by accident."""

    model_config = ConfigDict(extra="forbid")


class Job(Strict):
    """One job posting. Skills are IDs from configs/skills.yaml."""

    id: str
    title: str
    company: str
    location: str
    skills: list[str] = Field(min_length=1)
    description: str


class Profile(Strict):
    """What a student can do and is interested in. No name or contact details are needed."""

    skills: list[str] = Field(default_factory=list, max_length=50)
    interests: str = Field(default="", max_length=1000)


class SkillGap(BaseModel):
    """A job's skills, split by whether the student listed them."""

    matching: list[str]
    missing: list[str]


class Recommendation(BaseModel):
    """A ranked job with its score and reasons."""

    job: Job
    similarity: float
    gap: SkillGap
    reasons: list[str]


class Practice(BaseModel):
    """A practice task and where it came from."""

    skill: str
    task: str
    source: str
