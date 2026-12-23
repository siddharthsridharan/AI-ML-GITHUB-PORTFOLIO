"""Routes for explain."""

from fastapi import APIRouter

from api.schemas import RiskRequest

router = APIRouter(tags=["explain"])


@router.post("/explain")
def explain(request: RiskRequest) -> dict:
    """Explain one risk estimate."""
    raise NotImplementedError("explain is planned for Milestone D")
