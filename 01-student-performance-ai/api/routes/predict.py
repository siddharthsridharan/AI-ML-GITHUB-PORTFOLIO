"""Routes for predict."""

from fastapi import APIRouter

from api.schemas import PredictionRequest

router = APIRouter(tags=["predict"])


@router.post("/predict")
def predict(request: PredictionRequest) -> dict:
    """Predict a performance category."""
    raise NotImplementedError("predict is planned for Milestone D")
