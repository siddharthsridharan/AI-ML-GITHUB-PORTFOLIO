"""Flask application. Run with: flask --app api.main run --port 8000"""

from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify
from pydantic import ValidationError

from api.routes import health, leads, research
from leadgen.config import PROJECT_ROOT, load_config
from leadgen.errors import LeadError
from leadgen.storage.lead_store import LeadStore


def create_app(database: Path | None = None) -> Flask:
    """Build the application. Tests pass their own database file."""
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
    path = database or PROJECT_ROOT / load_config()["paths"]["database"]
    app.extensions["store"] = LeadStore(path)
    for module in (health, research, leads):
        app.register_blueprint(module.blueprint, url_prefix="/api")

    @app.errorhandler(ValidationError)
    def invalid_input(exc: ValidationError):
        """Explain which input fields are wrong."""
        errors = exc.errors(include_url=False, include_context=False, include_input=False)
        return jsonify(detail=errors), 422

    @app.errorhandler(LeadError)
    def lead_error(exc: LeadError):
        """Return a clear message for known problems."""
        return jsonify(detail=str(exc)), exc.status_code

    return app


app = create_app()
