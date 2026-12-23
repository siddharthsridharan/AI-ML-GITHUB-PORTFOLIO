"""Health-check endpoint."""

from flask import Blueprint, jsonify

from resume_screening.config import load_config

blueprint = Blueprint("health", __name__)


@blueprint.get("/health")
def health():
    """Confirm the service is running and report the build stage."""
    project = load_config()["project"]
    return jsonify(status="ok", project=project["name"], stage=project["stage"])
