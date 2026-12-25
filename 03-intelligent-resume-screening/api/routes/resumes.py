"""Read, match and export resumes. Nothing is saved on the server."""

import io

from flask import Blueprint, jsonify, request, send_file

from api.schemas import ExportRequest, MatchRequest
from resume_screening.config import load_config
from resume_screening.data import load_sample, load_skills
from resume_screening.errors import ScreeningError
from resume_screening.export.reviews import to_csv, to_excel
from resume_screening.matching.ranker import rank_resumes
from resume_screening.reading.files import read_resume
from resume_screening.reading.redaction import redact

blueprint = Blueprint("resumes", __name__)
EXCEL = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


@blueprint.get("/skills")
def skills():
    """List every known skill."""
    return jsonify(skills=[{"id": k, "label": v["label"]} for k, v in load_skills().items()])


@blueprint.get("/sample")
def sample():
    """Return the fictional job and resumes."""
    job, resumes = load_sample()
    return jsonify(job=job.model_dump(), resumes=[resume.model_dump() for resume in resumes])


@blueprint.post("/resumes/upload")
def upload():
    """Read one PDF or Word file and return its text without contact details."""
    file = request.files.get("file")
    if file is None:
        raise ScreeningError("Send a PDF or Word file in the 'file' field")
    limits = load_config()["uploads"]
    text = read_resume(file.stream.read(), limits["max_size_mb"], limits["max_pages"])
    text, removed = redact(text)
    if not text.strip():
        raise ScreeningError("No text is left after removing personal details")
    return jsonify(text=text, details_removed=removed)


@blueprint.post("/resumes/match")
def match():
    """Rank every resume and return the evidence."""
    body = MatchRequest.model_validate(request.get_json())
    results = rank_resumes(body.job, body.resumes, load_skills())
    return jsonify(results=[result.model_dump() for result in results])


@blueprint.post("/resumes/export")
def export():
    """Download decisions made by a person."""
    body = ExportRequest.model_validate(request.get_json())
    if body.format == "csv":
        content, kind = to_csv(body.reviews), "text/csv"
    else:
        content, kind = to_excel(body.reviews), EXCEL
    name = f"resume_reviews.{body.format}"
    return send_file(io.BytesIO(content), kind, as_attachment=True, download_name=name)
