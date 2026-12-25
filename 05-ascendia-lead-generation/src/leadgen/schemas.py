"""Data structures shared across the project."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class Status(StrEnum):
    """Where a company is in the workflow."""

    AWAITING_REVIEW = "awaiting_review"
    DUPLICATE = "duplicate"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    CONFLICT = "conflict"
    APPROVED = "approved"
    REJECTED = "rejected"


class Strict(BaseModel):
    """Refuse unknown fields, so contact details cannot slip in unnoticed."""

    model_config = ConfigDict(extra="forbid")


class SourceLine(Strict):
    """One piece of source text."""

    id: str = Field(min_length=1, max_length=40)
    text: str = Field(min_length=1, max_length=2000)


class Company(Strict):
    """A company to research. ``origin`` says where the record came from."""

    id: str = Field(pattern=r"^[A-Za-z0-9_]{1,20}$")
    name: str = Field(min_length=1, max_length=200)
    website: str = Field(default="", max_length=300)
    origin: str
    sources: list[SourceLine] = Field(min_length=1, max_length=20)


class Brief(Strict):
    """What the business team is looking for."""

    service: str
    country: str


class Finding(BaseModel):
    """A value with the exact text that supports it."""

    field: str
    value: str
    quote: str
    source_id: str


class Step(BaseModel):
    """One recorded agent action."""

    tool: str
    chosen_by: str
    result: str


class Lead(BaseModel):
    """The outcome for one company."""

    company: Company
    status: Status
    reason: str
    summary: str = ""
    findings: list[Finding] = Field(default_factory=list)
    steps: list[Step] = Field(default_factory=list)
