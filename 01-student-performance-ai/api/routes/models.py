"""Measured model results."""

import csv
import io

from flask import Blueprint, Response, jsonify

from api.results import load_results

blueprint = Blueprint("models", __name__)


@blueprint.get("/models/compare")
def compare():
    """Return the cross-validated comparison."""
    results = load_results()
    return jsonify({key: results[key] for key in ("method", "selected_model", "models")})


@blueprint.get("/models/importance")
def importance():
    """Return feature importance for the selected model."""
    results = load_results()
    return jsonify(
        model=results["selected_model"], feature_importance=results["feature_importance"]
    )


@blueprint.get("/reports/export")
def export():
    """Download the comparison as CSV."""
    rows = load_results()["models"]
    text = io.StringIO()
    writer = csv.DictWriter(text, fieldnames=rows[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    headers = {"Content-Disposition": "attachment; filename=model_comparison.csv"}
    return Response(text.getvalue(), mimetype="text/csv", headers=headers)
