"""Routes for review."""

from flask import Blueprint

blueprint = Blueprint("review", __name__)


@blueprint.get("/reviews")
def list_reviews():
    """List results that need review."""
    raise NotImplementedError("list_reviews is planned for Milestone D")


@blueprint.post("/reviews")
def create_review():
    """Record a human review."""
    raise NotImplementedError("create_review is planned for Milestone D")
