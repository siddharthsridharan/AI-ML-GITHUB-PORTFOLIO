"""Request models used to validate API input."""

from pydantic import Field

from leadgen.schemas import Brief, Company, Strict


class ResearchRequest(Brief):
    """Start research. Leave ``companies`` out to use the fictional sample."""

    planner: str = "rules"
    companies: list[Company] | None = Field(default=None, min_length=1, max_length=200)


class Decision(Strict):
    """A person's decision about one lead."""

    reviewer: str = Field(min_length=1, max_length=80, pattern=r"\S")
    note: str = Field(default="", max_length=500)
