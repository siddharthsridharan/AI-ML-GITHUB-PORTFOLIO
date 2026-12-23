"""Request and response models for the API."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Service status."""

    status: str
    project: str
    stage: str


class RiskRequest(BaseModel):
    """Input features for one configured condition."""

    condition: str
    features: dict[str, float | str | None] = Field(min_length=1)


class InfoRequest(BaseModel):
    """A general health information question."""

    question: str = Field(min_length=3, max_length=500)
