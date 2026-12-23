"""Request and response models for the API."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Service status."""

    status: str
    project: str
    stage: str


class ImportRequest(BaseModel):
    """Company rows supplied by the user."""

    records: list[dict[str, str | None]] = Field(min_length=1)


class ReviewDecision(BaseModel):
    """A person's decision about one lead."""

    approved: bool
    reviewer_id: str
