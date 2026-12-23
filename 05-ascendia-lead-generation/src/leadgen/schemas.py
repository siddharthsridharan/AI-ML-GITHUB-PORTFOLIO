"""Data structures shared across the pipeline."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class ReviewStatus(StrEnum):
    """Human review state."""

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class BusinessContact(BaseModel):
    """Publicly listed business contact details.

    The format fields record syntax checks only. They do not mean "verified".
    """

    email: str | None = None
    phone: str | None = None
    email_format_valid: bool | None = None
    phone_format_valid: bool | None = None


class CompanyRecord(BaseModel):
    """One company as described by a named source."""

    company_name: str
    source: str
    industry: str | None = None
    size: str | None = None
    location: str | None = None
    website: str | None = None
    description: str | None = None


class Lead(BaseModel):
    """A company record with its scores and review state."""

    company: CompanyRecord
    contact: BusinessContact = Field(default_factory=BusinessContact)
    completeness: float | None = Field(default=None, ge=0, le=1)
    confidence: float | None = Field(default=None, ge=0, le=1)
    status: ReviewStatus = ReviewStatus.PENDING
