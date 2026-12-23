"""Health-check endpoint."""

from typing import Annotated, Any

from fastapi import APIRouter, Depends

from api.dependencies import get_config
from api.schemas import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health")
def health(config: Annotated[dict[str, Any], Depends(get_config)]) -> HealthResponse:
    """Confirm the service is running and report the build stage."""
    project = config["project"]
    return HealthResponse(status="ok", project=project["name"], stage=project["stage"])
