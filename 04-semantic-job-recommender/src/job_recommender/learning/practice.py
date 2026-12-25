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


class DraftError(Exception):
    """The AI model did not give a usable task."""


def check_draft(task: str) -> str:
    """Return the task if it is safe to show."""
    task = " ".join(task.split())
    if not 40 <= len(task) <= 500:
        raise DraftError("The task is too short or too long")
    if NOT_ALLOWED.search(task):
        raise DraftError("The task contains a claim or a link")
    return task


def ask_ollama(label: str, model: str, client: httpx.Client) -> str:
    """Ask a model running locally through Ollama for one task."""
    prompt = (
        f"Write one small practice task for a student learning {label}. Use two or three "
        "sentences. Say what to build and how to check it. Do not describe the student, "
        "mention a resume or include links. Reply as JSON."
    )
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "format": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    }
    host = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    try:
        response = client.post(f"{host}/api/chat", json=payload)
        response.raise_for_status()
        task = json.loads(response.json()["message"]["content"])["task"]
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
        raise DraftError("The local model did not give a usable answer") from exc
    if not isinstance(task, str):
        raise DraftError("The local model did not return text")
    return check_draft(task)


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
