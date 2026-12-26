"""Request models used to validate API input."""

from pydantic import BaseModel, ConfigDict, Field

from student_performance.data.schema import RANGES

LOWEST_GRADE, HIGHEST_GRADE = RANGES["G1"]
FEWEST_FAILURES, MOST_FAILURES = RANGES["failures"]


class PredictionRequest(BaseModel):
    """What is known after the first grading period."""

    model_config = ConfigDict(extra="forbid")

    first_grade: int = Field(ge=LOWEST_GRADE, le=HIGHEST_GRADE)
    failures: int = Field(ge=FEWEST_FAILURES, le=MOST_FAILURES)
