"""Routes for explain."""

from fastapi import APIRouter

from api.schemas import PredictionRequest

router = APIRouter(tags=["explain"])


@router.post("/explain")
def explain(request: PredictionRequest) -> dict:
    """Explain one prediction."""
    raise NotImplementedError("explain is planned for Milestone D")
