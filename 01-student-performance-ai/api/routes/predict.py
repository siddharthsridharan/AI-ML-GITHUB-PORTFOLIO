"""Predict for one example."""

from flask import Blueprint, current_app, jsonify, request

from api.schemas import PredictionRequest
from student_performance.inference.predict import predict_one
from student_performance.models.registry import load_model

blueprint = Blueprint("predict", __name__)


@blueprint.post("/predict")
def predict():
    """Suggest whether a tutor check-in may help."""
    example = PredictionRequest.model_validate(request.get_json())
    if "model" not in current_app.extensions:
        current_app.extensions["model"] = load_model(current_app.config["ARTIFACTS"])
    model, metadata = current_app.extensions["model"]
    return jsonify(predict_one(model, metadata, example.first_grade, example.failures))
