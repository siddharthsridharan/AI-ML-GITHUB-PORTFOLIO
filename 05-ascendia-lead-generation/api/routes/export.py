"""Routes for export."""

from fastapi import APIRouter

router = APIRouter(tags=["export"])


@router.post("/export")
def export() -> dict:
    """Export approved leads to Excel."""
    raise NotImplementedError("export is planned for Milestone D")
