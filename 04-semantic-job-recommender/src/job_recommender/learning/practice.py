"""Suggest a practice task for a missing skill.

The AI model is optional. It sees only a skill name and never affects the ranking.
"""

from __future__ import annotations

import json
import os
import re

import httpx

from job_recommender.config import load_config
from job_recommender.errors import InvalidRequestError
from job_recommender.schemas import Practice

# A practice task must not claim experience, mention a resume or send the student to a link.
NOT_ALLOWED = re.compile(
    r"\b(you have|you are|you're|your experience|r[eé]sum[eé]|cv)\b|https?://|www\.",
    re.IGNORECASE,
)
# An address on the student's own computer is not an outside link.
OWN_COMPUTER = re.compile(
    r"https?://(?:localhost|127\.0\.0\.1)(?::\d+)?(?![\w@:-]|\.\w)", re.IGNORECASE
)
SENTENCE_END = re.compile(r"[.!?][`'\")]*(?=\s|$)")


class DraftError(Exception):
    """The AI model did not give a usable task."""


def check_draft(task: str) -> str:
    """Return the task if it is safe to show."""
    task = " ".join(task.split())
    if not 40 <= len(task) <= 500:
        raise DraftError("The task is too short or too long")
    if not SENTENCE_END.search(task):
        raise DraftError("The task is a title, not instructions")
    if "```" in task:
        raise DraftError("The task contains a block of code")
    if NOT_ALLOWED.search(OWN_COMPUTER.sub("", task)):
        raise DraftError("The task contains a claim or a link")
    return task


def ask_ollama(label: str, model: str, client: httpx.Client) -> str:
    """Ask a model running locally through Ollama for one task."""
    prompt = (
        f"Suggest one small practice task for learning {label}. "
        "build: one full sentence that starts with a verb and says what to make. "
        "check: one full sentence that says how to test that it works. Reply as JSON."
    )
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "format": {
            "type": "object",
            "properties": {"build": {"type": "string"}, "check": {"type": "string"}},
            "required": ["build", "check"],
        },
        "options": {"temperature": 0, "num_predict": 200},
    }
    host = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    try:
        response = client.post(f"{host}/api/chat", json=payload)
        response.raise_for_status()
        answer = json.loads(response.json()["message"]["content"])
        parts = [answer["build"], answer["check"]]
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
        raise DraftError("The local model did not give a usable answer") from exc
    if not all(isinstance(part, str) and part.strip() for part in parts):
        raise DraftError("The local model did not return text")
    return check_draft(" ".join(part.strip().rstrip(".") + "." for part in parts))


def suggest_practice(
    skill: str, skills: dict[str, dict], use_ai: bool = False, client: httpx.Client | None = None
) -> Practice:
    """Return an AI draft when asked for and usable, otherwise the built-in task."""
    if skill not in skills:
        raise InvalidRequestError(f"Unknown skill: {skill}")
    built_in = Practice(skill=skill, task=skills[skill]["practice"], source="Built-in task")
    if not use_ai:
        return built_in
    model = os.environ.get("OLLAMA_MODEL")
    if not model:
        return built_in.model_copy(update={"source": "Built-in task (no AI model is set up)"})
    timeout = load_config()["learning"]["ollama_timeout_seconds"]
    try:
        task = ask_ollama(skills[skill]["label"], model, client or httpx.Client(timeout=timeout))
    except DraftError:
        return built_in.model_copy(update={"source": "Built-in task (AI draft not usable)"})
    return Practice(skill=skill, task=task, source="AI draft. Check it before you use it")
