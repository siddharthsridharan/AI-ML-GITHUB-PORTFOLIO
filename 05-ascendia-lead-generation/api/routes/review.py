"""Routes for review."""

from fastapi import APIRouter

from api.schemas import ReviewDecision

router = APIRouter(tags=["review"])


@router.get("/review")
def list_pending() -> dict:
    """List leads that need review."""
    raise NotImplementedError("list_pending is planned for Milestone D")


@router.post("/review/{lead_id}")
def decide(lead_id: str, request: ReviewDecision) -> dict:
    """Record a review decision."""
    raise NotImplementedError("decide is planned for Milestone D")
