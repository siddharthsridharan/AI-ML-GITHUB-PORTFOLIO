"""Review and export leads."""

import io

from flask import Blueprint, current_app, jsonify, request, send_file

from api.schemas import Decision
from leadgen.errors import InvalidRequestError
from leadgen.export.excel_export import build_workbook
from leadgen.schemas import Status

blueprint = Blueprint("leads", __name__)
EXCEL = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


def _run_id() -> str:
    run_id = request.args.get("run_id")
    if not run_id:
        raise InvalidRequestError("Add ?run_id= with the research run to use")
    return run_id


def _decide(lead_id: str, approve: bool):
    decision = Decision.model_validate(request.get_json())
    store = current_app.extensions["store"]
    return jsonify(store.decide(lead_id, approve, decision.reviewer.strip(), decision.note))


@blueprint.get("/leads")
def list_leads():
    """List the leads in one run."""
    return jsonify(leads=current_app.extensions["store"].list_leads(_run_id()))


@blueprint.get("/leads/<lead_id>/evidence")
def evidence(lead_id: str):
    """Return the exact source text behind a lead."""
    lead = current_app.extensions["store"].get_lead(lead_id)
    keys = ("id", "status", "reason", "summary", "findings", "steps")
    return jsonify({key: lead[key] for key in keys} | {"sources": lead["company"]["sources"]})


@blueprint.post("/leads/<lead_id>/approve")
def approve(lead_id: str):
    """Approve a lead that has complete evidence."""
    return _decide(lead_id, approve=True)


@blueprint.post("/leads/<lead_id>/reject")
def reject(lead_id: str):
    """Reject a lead."""
    return _decide(lead_id, approve=False)


@blueprint.get("/leads/export")
def export():
    """Download approved leads as an Excel file."""
    leads = current_app.extensions["store"].list_leads(_run_id(), Status.APPROVED)
    content = io.BytesIO(build_workbook(leads))
    return send_file(content, EXCEL, as_attachment=True, download_name="approved_leads.xlsx")
