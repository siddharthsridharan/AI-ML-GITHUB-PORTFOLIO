"""Aggregate dataset figures."""

from flask import Blueprint, jsonify

from api.results import load_results

blueprint = Blueprint("analytics", __name__)


@blueprint.get("/analytics/summary")
def summary():
    """Return aggregate figures only, never individual students."""
    return jsonify(load_results()["dataset"])
