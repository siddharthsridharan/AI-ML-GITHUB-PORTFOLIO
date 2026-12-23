"""Routes for info."""

from fastapi import APIRouter

from api.schemas import InfoRequest

router = APIRouter(tags=["info"])


@router.post("/info")
def health_info(request: InfoRequest) -> dict:
    """Answer from approved sources with citations."""
    raise NotImplementedError("health_info is planned for Milestone D")
