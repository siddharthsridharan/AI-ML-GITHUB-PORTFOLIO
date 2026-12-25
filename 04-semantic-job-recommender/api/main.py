"""Flask application. Run with: flask --app api.main run --port 8000"""

from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify
from pydantic import ValidationError

from api.routes import health, jobs, skills
from job_recommender.config import PROJECT_ROOT, load_config
from job_recommender.data import load_jobs, load_skills
from job_recommender.errors import JobError
from job_recommender.matching.recommender import Recommender
from job_recommender.storage.saved_jobs import SavedJobs


def create_app(database: Path | None = None) -> Flask:
    """Build the application. Tests pass their own database file."""
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 64 * 1024
    app.extensions["recommender"] = Recommender(load_jobs(), load_skills())
    path = database or PROJECT_ROOT / load_config()["paths"]["database"]
    app.extensions["saved"] = SavedJobs(path)
    for module in (health, jobs, skills):
        app.register_blueprint(module.blueprint, url_prefix="/api")

    @app.errorhandler(ValidationError)
    def invalid_input(exc: ValidationError):
        """Explain which input field is wrong."""
        error = exc.errors(include_url=False, include_context=False, include_input=False)[0]
        field = ".".join(str(part) for part in error["loc"])
        return jsonify(detail=f"{field}: {error['msg']}"), 422

    @app.errorhandler(JobError)
    def job_error(exc: JobError):
        """Return a clear message for known problems."""
        return jsonify(detail=str(exc)), exc.status_code

    return app


app = create_app()
