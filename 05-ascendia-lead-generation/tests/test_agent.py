"""Tests for the workflow and its limits."""

import json

import httpx
import pytest

from leadgen.agent.planner import OllamaPlanner, PlannerError, RulesPlanner
from leadgen.agent.workflow import research_company
from leadgen.errors import InvalidRequestError
from leadgen.pipeline import make_planner, run_research
from leadgen.schemas import Brief, Status

EXPECTED = {
    "A01": Status.AWAITING_REVIEW,
    "A02": Status.DUPLICATE,
    "A03": Status.INSUFFICIENT_EVIDENCE,
    "A04": Status.CONFLICT,
    "A05": Status.INSUFFICIENT_EVIDENCE,
}


class ReversePlanner:
    name = "reverse"

    def choose(self, remaining, completed):
        return remaining[-1]


class RoguePlanner:
    """Always asks for something it is not allowed to do."""

    name = "rogue"

    def choose(self, remaining, completed):
        return "approve_lead"


def ollama(handler):
    client = httpx.Client(transport=httpx.MockTransport(handler))
    return OllamaPlanner("test-model", "http://localhost:11434", 1, client)


def test_sample_scenarios(leads):
    assert {key: lead.status for key, lead in leads.items()} == EXPECTED


def test_seller_to_engineering_firms_needs_evidence(make_company, brief):
    text = "We sell software to structural engineering companies. Our office is in Leeds."
    lead = run_research(brief, RulesPlanner(), [make_company(text)])[0]
    assert lead.status is Status.INSUFFICIENT_EVIDENCE
    assert [finding.field for finding in lead.findings] == ["location"]


def test_every_summary_quote_comes_from_a_source(leads):
    texts = {s.id: s.text for lead in leads.values() for s in lead.company.sources}
    for lead in leads.values():
        assert all(finding.quote in texts[finding.source_id] for finding in lead.findings)


def test_order_of_checks_does_not_change_results(brief):
    results = run_research(brief, ReversePlanner())
    assert {lead.company.id: lead.status for lead in results} == EXPECTED


def test_planner_cannot_choose_a_forbidden_action(brief):
    results = run_research(brief, RoguePlanner())
    assert {lead.company.id: lead.status for lead in results} == EXPECTED
    tools = {step.tool for lead in results for step in lead.steps}
    assert "approve_lead" not in tools
    assert results[0].steps[1].chosen_by == "rules (fallback)"


def test_agent_stops_at_the_step_limit(brief, terms, make_company):
    company = make_company("We offer structural engineering. Our office is in Leeds.")
    lead = research_company(company, [], brief, terms, RulesPlanner(), max_steps=2)
    assert lead.status is Status.INSUFFICIENT_EVIDENCE
    assert "check_location" in lead.reason


def test_office_in_another_country_is_not_a_match(brief, make_company):
    company = make_company("We offer structural engineering. Our office is in Austin.")
    lead = run_research(brief, RulesPlanner(), [company])[0]
    assert lead.status is Status.INSUFFICIENT_EVIDENCE
    assert "United States" in lead.reason


def test_unknown_brief_and_origin_are_refused(brief, make_company):
    with pytest.raises(InvalidRequestError, match="Unknown option"):
        run_research(Brief(service="plumbing", country="India"), RulesPlanner())
    with pytest.raises(InvalidRequestError, match="Origin not permitted"):
        run_research(brief, RulesPlanner(), [make_company("x", origin="scraped")])


def test_ollama_receives_only_check_names(brief):
    prompts = []

    def handler(request):
        body = json.loads(request.content)
        prompts.append(request.content.decode())
        choice = body["format"]["properties"]["check"]["enum"][-1]
        return httpx.Response(200, json={"message": {"content": json.dumps({"check": choice})}})

    results = run_research(brief, ollama(handler))
    assert {lead.company.id: lead.status for lead in results} == EXPECTED
    assert results[0].steps[1].chosen_by == "ollama"
    assert not any("Harbourline" in prompt or "Leeds" in prompt for prompt in prompts)


@pytest.mark.parametrize(
    "response",
    [
        httpx.Response(500),
        httpx.Response(200, text="not json"),
        httpx.Response(200, json={"message": {"content": '{"check": "send_email"}'}}),
        httpx.Response(200, json={"message": {"content": "[]"}}),
    ],
)
def test_bad_ollama_answers_are_refused(response):
    with pytest.raises(PlannerError):
        ollama(lambda _: response).choose(["check_service"], [])


def test_ollama_needs_a_model_name(monkeypatch):
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    with pytest.raises(InvalidRequestError, match="OLLAMA_MODEL"):
        make_planner("ollama")
