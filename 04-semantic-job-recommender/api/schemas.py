"""Request models used to validate API input."""

from pydantic import BaseModel, Field


class RecommendationRequest(BaseModel):
    """User details needed for recommendations."""

    skills: list[str] = Field(min_length=1)
    summary: str = ""
    preferred_titles: list[str] = Field(default_factory=list)
    preferred_locations: list[str] = Field(default_factory=list)
    experience_years: float | None = Field(default=None, ge=0)
    top_k: int = Field(default=10, ge=1, le=50)


class FeedbackRequest(BaseModel):
    """Feedback on one recommendation."""

    session_id: str
    job_id: str
    relevant: bool
