"""Routes for recommendations."""

from flask import Blueprint

blueprint = Blueprint("recommendations", __name__)


@blueprint.post("/recommendations")
def recommend():
    """Recommend jobs for a profile."""
    raise NotImplementedError("recommend is planned for Milestone D")
