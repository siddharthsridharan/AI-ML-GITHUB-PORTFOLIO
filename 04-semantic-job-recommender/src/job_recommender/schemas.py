"""Data structures shared across the pipeline."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Job(BaseModel):
    """One job posting. Missing values stay empty instead of being guessed."""

    job_id: str
    title: str
    description: str
    skills: list[str] = Field(default_factory=list)
    location: str | None = None
    min_experience_years: float | None = Field(default=None, ge=0)


class UserProfile(BaseModel):
    """Job-related details and preferences supplied by the user."""

    skills: list[str] = Field(default_factory=list)
    summary: str = ""
    preferred_titles: list[str] = Field(default_factory=list)
    preferred_locations: list[str] = Field(default_factory=list)
    experience_years: float | None = Field(default=None, ge=0)


class Recommendation(BaseModel):
    """A ranked job with its score and reasons."""

    job: Job
    score: float
    score_parts: dict[str, float] = Field(default_factory=dict)
    reasons: list[str] = Field(default_factory=list)
