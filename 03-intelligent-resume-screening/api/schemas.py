"""Request models used to validate API input."""

from typing import Literal

from pydantic import Field

from resume_screening.schemas import JobDescription, Resume, Review, Strict


class MatchRequest(Strict):
    """A job and the resumes to compare with it."""

    job: JobDescription
    resumes: list[Resume] = Field(min_length=1, max_length=100)


class ExportRequest(Strict):
    """Reviewed results to download."""

    reviews: list[Review] = Field(min_length=1, max_length=100)
    format: Literal["xlsx", "csv"] = "xlsx"
