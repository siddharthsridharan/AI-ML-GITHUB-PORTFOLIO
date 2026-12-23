"""Routes for leads."""

from fastapi import APIRouter

from api.schemas import ImportRequest

router = APIRouter(tags=["leads"])


@router.get("/leads")
def list_leads() -> dict:
    """List processed leads."""
    raise NotImplementedError("list_leads is planned for Milestone D")


@router.post("/leads/import")
def import_leads(request: ImportRequest) -> dict:
    """Process supplied company records."""
    raise NotImplementedError("import_leads is planned for Milestone D")
