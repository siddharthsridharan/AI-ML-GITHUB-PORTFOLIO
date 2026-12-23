"""Routes for resumes."""

from flask import Blueprint

blueprint = Blueprint("resumes", __name__)


@blueprint.post("/resumes")
def upload_resume():
    """Check and parse an uploaded resume."""
    raise NotImplementedError("upload_resume is planned for Milestone D")
