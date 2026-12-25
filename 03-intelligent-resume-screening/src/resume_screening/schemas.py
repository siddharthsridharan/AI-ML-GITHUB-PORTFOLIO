"""Data structures shared across the project.

Protected characteristics are deliberately absent and must not be added.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    """Refuse unknown fields, so personal details cannot be added by accident."""

    model_config = ConfigDict(extra="forbid")


class Resume(Strict):
    """Resume text under a neutral ID, not a name."""

    id: str = Field(pattern=r"^P\d{2,3}$")
    text: str = Field(min_length=1, max_length=50_000)


class JobDescription(Strict):
    """The role to compare resumes with."""

    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=10_000)
    required_skills: list[str] = Field(min_length=1, max_length=20)


class Evidence(StrEnum):
    """What the text says about a skill. None of these prove ability."""

    MENTIONED = "mentioned"
    UNCLEAR = "unclear"
    NOT_FOUND = "not_found"


class SkillEvidence(BaseModel):
    """One required skill with the sentences that mention it."""

    skill: str
    label: str
    status: Evidence
    quotes: list[str]


class Match(BaseModel):
    """A ranked resume with its evidence. A person makes the decision."""

    id: str
    similarity: float
    skills: list[SkillEvidence]


class Decision(StrEnum):
    """Choices a reviewer can make."""

    SHORTLIST = "shortlist"
    DISCUSS = "discuss"
    NOT_SELECTED = "not_selected"


class Review(Strict):
    """A named person's decision and reason."""

    id: str = Field(pattern=r"^P\d{2,3}$")
    similarity: float = Field(ge=0, le=1)
    mentioned: list[str] = Field(default_factory=list, max_length=20)
    unclear: list[str] = Field(default_factory=list, max_length=20)
    not_found: list[str] = Field(default_factory=list, max_length=20)
    decision: Decision
    reviewer: str = Field(min_length=1, max_length=80, pattern=r"\S")
    reason: str = Field(min_length=1, max_length=1000, pattern=r"\S")
