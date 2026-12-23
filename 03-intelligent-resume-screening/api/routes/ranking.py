"""Routes for ranking."""

from flask import Blueprint

blueprint = Blueprint("ranking", __name__)


@blueprint.post("/ranking")
def rank():
    """Rank resumes for a job."""
    raise NotImplementedError("rank is planned for Milestone D")
