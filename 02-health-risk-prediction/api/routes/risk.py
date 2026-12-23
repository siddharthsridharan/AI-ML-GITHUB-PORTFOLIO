"""Routes for risk."""

from fastapi import APIRouter

from api.schemas import RiskRequest

router = APIRouter(tags=["risk"])


@router.post("/risk")
def estimate_risk(request: RiskRequest) -> dict:
    """Estimate risk for one condition."""
    raise NotImplementedError("estimate_risk is planned for Milestone D")
