"""Recommend, show and save jobs."""

from flask import Blueprint, current_app, jsonify, request

from api.schemas import RecommendRequest, SaveRequest
from job_recommender.data import get_job
from job_recommender.schemas import Profile

blueprint = Blueprint("jobs", __name__)


@blueprint.post("/jobs/recommend")
def recommend():
    """Rank jobs for a profile. The profile is not stored."""
    body = RecommendRequest.model_validate(request.get_json())
    profile = Profile(skills=body.skills, interests=body.interests)
    results = current_app.extensions["recommender"].recommend(profile, body.limit)
    return jsonify(recommendations=[item.model_dump() for item in results])


@blueprint.get("/jobs/<job_id>")
def details(job_id: str):
    """Return one job."""
    return jsonify(get_job(job_id).model_dump())


@blueprint.get("/jobs/saved")
def saved():
    """Return the saved jobs."""
    ids = current_app.extensions["saved"].all()
    return jsonify(jobs=[get_job(job_id).model_dump() for job_id in ids])


@blueprint.post("/jobs/saved")
def save():
    """Save a job."""
    job = get_job(SaveRequest.model_validate(request.get_json()).job_id)
    current_app.extensions["saved"].add(job.id)
    return jsonify(job.model_dump()), 201


@blueprint.delete("/jobs/saved/<job_id>")
def remove(job_id: str):
    """Remove a saved job."""
    current_app.extensions["saved"].remove(job_id)
    return "", 204
