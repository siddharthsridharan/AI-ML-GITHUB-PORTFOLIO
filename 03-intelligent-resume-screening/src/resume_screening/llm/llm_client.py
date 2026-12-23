"""Provider-neutral entry point for the optional GenAI feature.

No provider has been chosen yet. The rest of the project must work without one.
"""

from __future__ import annotations

import os


def is_configured() -> bool:
    """Return True when all LLM settings are present in the environment."""
    return all(os.environ.get(key) for key in ("LLM_PROVIDER", "LLM_MODEL", "LLM_API_KEY"))


def complete(system: str, prompt: str) -> str:
    """Send a prompt to the configured provider and return its text response."""
    raise NotImplementedError("complete is planned for Milestone D")
