"""Request models used to validate API input."""

from pydantic import BaseModel, Field


class RankingRequest(BaseModel):
    """Resumes to rank against one job description."""

    job_title: str = Field(min_length=1)
    job_description: str = Field(min_length=1)
    resume_ids: list[str] = Field(min_length=1)


class ReviewRequest(BaseModel):
    """A human reviewer's notes."""

    resume_id: str
    job_id: str
    reviewer_id: str
    notes: str = ""
