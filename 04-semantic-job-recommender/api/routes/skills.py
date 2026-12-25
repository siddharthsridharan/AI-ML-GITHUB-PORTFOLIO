"""List skills, compare them with a job and suggest practice."""

from flask import Blueprint, jsonify, request

from api.schemas import GapRequest, PracticeRequest
from job_recommender.data import get_job, load_skills
from job_recommender.learning.practice import suggest_practice
from job_recommender.matching.skills import check_skills, skill_gap

blueprint = Blueprint("skills", __name__)


@blueprint.get("/skills")
def list_skills():
    """Return every known skill."""
    return jsonify(skills=[{"id": k, "label": v["label"]} for k, v in load_skills().items()])


@blueprint.post("/skills/gap")
def gap():
    """Return matching and missing skills for one job."""
    body = GapRequest.model_validate(request.get_json())
    check_skills(body.skills, load_skills())
    return jsonify(skill_gap(body.skills, get_job(body.job_id)).model_dump())


@blueprint.post("/ai/learning-plan")
def learning_plan():
    """Suggest a practice task for one skill."""
    body = PracticeRequest.model_validate(request.get_json())
    return jsonify(suggest_practice(body.skill, load_skills(), body.use_ai).model_dump())
