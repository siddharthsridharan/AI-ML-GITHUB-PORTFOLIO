"""Routes for assistant."""

from flask import Blueprint

blueprint = Blueprint("assistant", __name__)


@blueprint.post("/assistant")
def summarize():
    """Summarize a match using job fields."""
    raise NotImplementedError("summarize is planned for Milestone D")
