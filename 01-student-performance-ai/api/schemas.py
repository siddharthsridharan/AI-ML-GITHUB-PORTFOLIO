"""Request models used to validate API input."""

from pydantic import BaseModel, ConfigDict, Field


class PredictionRequest(BaseModel):
    """What is known after the first grading period."""

    model_config = ConfigDict(extra="forbid")

    first_grade: int = Field(ge=0, le=20)
    failures: int = Field(ge=0, le=3)
