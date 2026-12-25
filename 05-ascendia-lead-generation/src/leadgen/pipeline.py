"""Connect the sources, the agent and the settings."""

from __future__ import annotations

import os

from leadgen.agent.planner import OllamaPlanner, Planner, RulesPlanner
from leadgen.agent.workflow import research_all
from leadgen.config import PROJECT_ROOT, load_config
from leadgen.errors import InvalidRequestError
from leadgen.schemas import Brief, Company, Lead
from leadgen.sources.loader import check_companies, load_sample


def make_planner(name: str) -> Planner:
    """Return the rules planner, or the optional local model."""
    if name == "rules":
        return RulesPlanner()
    if name == "ollama":
        model = os.environ.get("OLLAMA_MODEL")
        if not model:
            raise InvalidRequestError("Set OLLAMA_MODEL to use the local model")
        host = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
        return OllamaPlanner(model, host, load_config()["agent"]["ollama_timeout_seconds"])
    raise InvalidRequestError("Planner must be 'rules' or 'ollama'")


def run_research(
    brief: Brief, planner: Planner, companies: list[Company] | None = None
) -> list[Lead]:
    """Research the supplied companies, or the fictional sample when none are given."""
    config = load_config()
    if companies is None:
        companies = load_sample(PROJECT_ROOT / config["paths"]["sample"])
    check_companies(companies, load_config("permitted_sources")["permitted_origins"])
    terms = load_config("research_terms")
    return research_all(companies, brief, terms, planner, config["agent"]["max_steps"])
