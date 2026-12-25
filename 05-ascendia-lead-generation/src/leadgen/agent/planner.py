"""Choose which permitted check to run next.

A planner only picks a name from a list. It cannot run code, approve a lead or contact anyone.
"""

from __future__ import annotations

import json
from typing import Protocol

import httpx


class PlannerError(Exception):
    """The planner did not give a usable answer."""


class Planner(Protocol):
    """Anything that can choose the next check."""

    name: str

    def choose(self, remaining: list[str], completed: list[str]) -> str:
        """Return one name from ``remaining``."""
        ...


class RulesPlanner:
    """Default planner: always take the first remaining check."""

    name = "rules"

    def choose(self, remaining: list[str], completed: list[str]) -> str:
        """Return the first remaining check."""
        return remaining[0]


class OllamaPlanner:
    """Optional planner that asks a model running locally through Ollama.

    The model sees only the names of checks. No company text is sent, so instructions hidden in a
    web page cannot influence it.
    """

    name = "ollama"

    def __init__(self, model: str, host: str, timeout: float, client: httpx.Client | None = None):
        self.model = model
        self.url = f"{host.rstrip('/')}/api/chat"
        self.client = client or httpx.Client(timeout=timeout)

    def choose(self, remaining: list[str], completed: list[str]) -> str:
        """Ask the model for one name and check that it is permitted."""
        prompt = (
            f"Completed checks: {completed or 'none'}. Remaining checks: {remaining}. "
            "Choose the next check. Reply as JSON."
        )
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "options": {"temperature": 0},
            "format": {
                "type": "object",
                "properties": {"check": {"type": "string", "enum": remaining}},
                "required": ["check"],
            },
        }
        try:
            response = self.client.post(self.url, json=payload)
            response.raise_for_status()
            choice = json.loads(response.json()["message"]["content"])["check"]
        except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
            raise PlannerError("The local model did not give a usable answer") from exc
        if choice not in remaining:
            raise PlannerError("The local model chose a check that is not permitted")
        return choice
