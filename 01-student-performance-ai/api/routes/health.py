"""Health-check endpoint."""

from flask import Blueprint, current_app, jsonify

from student_performance.config import load_config

blueprint = Blueprint("health", __name__)


@blueprint.get("/health")
def health():
    """Confirm the service is running and say whether a model is available."""
    project = load_config()["project"]
    ready = (current_app.config["ARTIFACTS"] / "model.joblib").is_file()
    return jsonify(status="ok", project=project["name"], stage=project["stage"], model_ready=ready)
