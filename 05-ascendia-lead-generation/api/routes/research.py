"""Start and inspect research runs."""

from flask import Blueprint, current_app, jsonify, request

from api.schemas import ResearchRequest
from leadgen.config import load_config
from leadgen.pipeline import make_planner, run_research
from leadgen.schemas import Brief

blueprint = Blueprint("research", __name__)


@blueprint.get("/research/options")
def options():
    """List the services and countries this project has terms for."""
    terms = load_config("research_terms")
    return jsonify(services=list(terms["services"]), countries=list(terms["countries"]))


@blueprint.post("/research/start")
def start():
    """Research the companies and save the results for review."""
    body = ResearchRequest.model_validate(request.get_json())
    brief = Brief(service=body.service, country=body.country)
    leads = run_research(brief, make_planner(body.planner), body.companies)
    store = current_app.extensions["store"]
    run_id = store.save_run(brief, body.planner, leads)
    return jsonify(store.get_run(run_id)), 201


@blueprint.get("/research/<run_id>")
def progress(run_id: str):
    """Return the number of leads in each state."""
    return jsonify(current_app.extensions["store"].get_run(run_id))
