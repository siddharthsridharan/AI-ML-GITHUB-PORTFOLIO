"""Block sources that are not permitted.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from typing import Any


def is_permitted(source: str, policy: dict[str, Any]) -> bool:
    """Return True only for sources explicitly allowed by the policy."""
    raise NotImplementedError("is_permitted is planned for Milestone B")
