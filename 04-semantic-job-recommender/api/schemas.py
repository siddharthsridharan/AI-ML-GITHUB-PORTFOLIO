"""Request models used to validate API input."""

from pydantic import Field

from job_recommender.schemas import Profile, Strict


class RecommendRequest(Profile):
    """A profile and the number of jobs to return."""

    limit: int = Field(default=5, ge=1, le=20)


class GapRequest(Strict):
    """Compare chosen skills with one job."""

    skills: list[str] = Field(max_length=50)
    job_id: str


class PracticeRequest(Strict):
    """Ask for a practice task."""

    skill: str
    use_ai: bool = False


class SaveRequest(Strict):
    """Save one job."""

    job_id: str
