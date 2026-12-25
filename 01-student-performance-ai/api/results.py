"""Read the measured results saved by scripts/train.py."""

import json
from typing import Any

from flask import current_app


def load_results() -> dict[str, Any]:
    """Return the saved results."""
    return json.loads(current_app.config["RESULTS"].read_text(encoding="utf-8"))
