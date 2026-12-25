"""Check a dataset before it is used."""

import pandas as pd
from flask import Blueprint, jsonify, request

from student_performance.data.schema import validate_schema

blueprint = Blueprint("data", __name__)


@blueprint.post("/data/validate")
def validate():
    """Check an uploaded CSV. The file is read in memory and never saved."""
    upload = request.files.get("file")
    if upload is None:
        return jsonify(detail="Send a CSV in the 'file' field"), 400
    try:
        frame = pd.read_csv(upload.stream, sep=None, engine="python")
    except (ValueError, UnicodeDecodeError, pd.errors.ParserError):
        return jsonify(detail="The file could not be read as CSV"), 400
    problems = validate_schema(frame)
    return jsonify(valid=not problems, rows=len(frame), problems=problems)
