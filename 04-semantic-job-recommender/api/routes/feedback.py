"""Routes for feedback."""

from flask import Blueprint

blueprint = Blueprint("feedback", __name__)


@blueprint.post("/feedback")
def create_feedback():
    """Save feedback on a recommendation."""
    raise NotImplementedError("create_feedback is planned for Milestone D")
