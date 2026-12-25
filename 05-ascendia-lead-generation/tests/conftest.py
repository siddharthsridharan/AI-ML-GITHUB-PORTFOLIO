"""Shared fixtures. All company records in the tests are fictional."""

import pytest

from api.main import create_app
from leadgen.agent.planner import RulesPlanner
from leadgen.config import load_config
from leadgen.pipeline import run_research
from leadgen.schemas import Brief, Company

BRIEF = {"service": "structural engineering", "country": "United Kingdom"}


@pytest.fixture(scope="session")
def terms():
    return load_config("research_terms")


@pytest.fixture
def brief():
    return Brief(**BRIEF)


@pytest.fixture
def leads(brief):
    """Results for the five sample companies, keyed by company ID."""
    return {lead.company.id: lead for lead in run_research(brief, RulesPlanner())}


@pytest.fixture
def make_company():
    """Build a fictional company from source sentences."""

    def build(*texts, **fields):
        sources = [{"id": f"S{i}", "text": text} for i, text in enumerate(texts, 1)]
        base = {"id": "T1", "name": "Test Co", "origin": "supplied_by_user", "sources": sources}
        return Company.model_validate(base | fields)

    return build


@pytest.fixture
def client(tmp_path):
    return create_app(tmp_path / "leads.db").test_client()


@pytest.fixture
def run_id(client):
    return client.post("/api/research/start", json=BRIEF).get_json()["id"]
