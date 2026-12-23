"""Flask application. Run with: flask --app api.main run --port 8000"""

from flask import Flask, jsonify

from api.routes import assistant, feedback, health, recommendations


def create_app() -> Flask:
    """Build the application and register its routes."""
    app = Flask(__name__)
    for module in (health, recommendations, feedback, assistant):
        app.register_blueprint(module.blueprint, url_prefix="/api")

    @app.errorhandler(NotImplementedError)
    def not_implemented(exc: NotImplementedError):
        """Report unbuilt features as HTTP 501 instead of a generic server error."""
        return jsonify(detail=str(exc) or "Not implemented"), 501

    return app


app = create_app()
