"""Flask application. Run with: flask --app api.main run --port 8000"""

from __future__ import annotations

from flask import Flask, jsonify
from pydantic import ValidationError
from werkzeug.exceptions import RequestEntityTooLarge

from api.routes import health, resumes
from resume_screening.config import load_config
from resume_screening.errors import ScreeningError


def create_app() -> Flask:
    """Build the application. It has no database and saves no resumes."""
    app = Flask(__name__)
    # A little room is added for the form data around the file.
    megabytes = load_config()["uploads"]["max_size_mb"] + 1
    app.config["MAX_CONTENT_LENGTH"] = megabytes * 1024 * 1024
    for module in (health, resumes):
        app.register_blueprint(module.blueprint, url_prefix="/api")

    @app.errorhandler(ValidationError)
    def invalid_input(exc: ValidationError):
        """Explain which input field is wrong, without repeating its contents."""
        error = exc.errors(include_url=False, include_context=False, include_input=False)[0]
        field = ".".join(str(part) for part in error["loc"])
        return jsonify(detail=f"{field}: {error['msg']}"), 422

    @app.errorhandler(ScreeningError)
    def screening_error(exc: ScreeningError):
        """Return a clear message for known problems."""
        return jsonify(detail=str(exc)), exc.status_code

    @app.errorhandler(RequestEntityTooLarge)
    def too_large(_: RequestEntityTooLarge):
        """Explain the upload limit."""
        return jsonify(detail="The upload is too large"), 413

    return app


app = create_app()
