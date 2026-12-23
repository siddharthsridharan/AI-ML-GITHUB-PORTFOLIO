"""Data structures shared across the pipeline.

Protected characteristics are deliberately absent and must not be added.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class ParsedResume(BaseModel):
    """Job-related information extracted from a resume."""

    resume_id: str
    text: str
    skills: list[str] = Field(default_factory=list)
    experience_years: float | None = Field(default=None, ge=0)


class JobDescription(BaseModel):
    """Requirements for one role."""

    job_id: str
    title: str
    text: str
    required_skills: list[str] = Field(default_factory=list)


class MatchResult(BaseModel):
    """A score with its evidence. A person makes the decision."""

    resume_id: str
    job_id: str
    score: float
    matched_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)
