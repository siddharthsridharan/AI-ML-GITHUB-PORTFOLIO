"""Load company records and refuse origins that are not permitted."""

from __future__ import annotations

import json
from pathlib import Path

from leadgen.errors import InvalidRequestError
from leadgen.schemas import Company


def load_sample(path: Path) -> list[Company]:
    """Load the fictional companies included with the project."""
    records = json.loads(path.read_text(encoding="utf-8"))["companies"]
    return [Company.model_validate(record) for record in records]


def check_companies(companies: list[Company], permitted: dict[str, str]) -> None:
    """Stop if any record has an origin that is not permitted or a repeated ID."""
    if blocked := sorted({c.origin for c in companies} - set(permitted)):
        raise InvalidRequestError(f"Origin not permitted: {', '.join(blocked)}")
    ids = [company.id for company in companies]
    if len(ids) != len(set(ids)):
        raise InvalidRequestError("Each company needs a different ID")
