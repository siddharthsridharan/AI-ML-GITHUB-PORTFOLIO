"""Flask application. Run with: flask --app api.main run --port 8000"""

from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify
from pydantic import ValidationError

from api.routes import analytics, data, health, models, predict
from student_performance.config import PROJECT_ROOT, load_config


def create_app(artifacts: Path | None = None, results: Path | None = None) -> Flask:
    """Build the application. Tests pass their own file locations."""
    paths = load_config()["paths"]
    app = Flask(__name__)
    app.config["ARTIFACTS"] = artifacts or PROJECT_ROOT / paths["artifacts"]
    app.config["RESULTS"] = results or PROJECT_ROOT / paths["results"]
    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
    for module in (health, data, analytics, models, predict):
        app.register_blueprint(module.blueprint, url_prefix="/api")

    @app.errorhandler(ValidationError)
    def invalid_input(exc: ValidationError):
        """Explain which input fields are wrong."""
        errors = exc.errors(include_url=False, include_context=False, include_input=False)
        return jsonify(detail=errors), 422

    @app.errorhandler(FileNotFoundError)
    def not_trained(_: FileNotFoundError):
        """Report a missing model or results file."""
        return jsonify(detail="Not available yet. Run: python scripts/train.py"), 503

    return app


app = create_app()
