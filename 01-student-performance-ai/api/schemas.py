"""Request and response models for the API."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Service status."""

    status: str
    project: str
    stage: str


class PredictionRequest(BaseModel):
    """Input features. Replace with named fields once the schema is final."""

    features: dict[str, float | str | None] = Field(min_length=1)
