"""Readable names shared by the dashboard pages."""

EVIDENCE = {"mentioned": "Mentioned", "unclear": "Unclear", "not_found": "Not found"}
DECISIONS = {"shortlist": "Shortlist", "discuss": "Discuss", "not_selected": "Not selected"}


def skills_with(match: dict, status: str) -> list[str]:
    """Return the labels of required skills with one evidence status."""
    return [item["label"] for item in match["skills"] if item["status"] == status]
