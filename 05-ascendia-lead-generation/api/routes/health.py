"""Health-check endpoint."""

from flask import Blueprint, jsonify

from leadgen.config import load_config

blueprint = Blueprint("health", __name__)


@blueprint.get("/health")
def health():
    """Confirm the service is running."""
    project = load_config()["project"]
    return jsonify(status="ok", project=project["name"], stage=project["stage"])
