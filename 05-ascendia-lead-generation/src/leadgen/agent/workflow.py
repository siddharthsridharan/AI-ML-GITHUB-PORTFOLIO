"""Research each company with a small, bounded agent."""

from __future__ import annotations

from typing import Any

from leadgen.agent.planner import Planner, PlannerError, RulesPlanner
from leadgen.errors import InvalidRequestError
from leadgen.evidence.checks import find_offices, find_service
from leadgen.evidence.duplicates import find_duplicate
from leadgen.schemas import Brief, Company, Finding, Lead, Status, Step

CHECKS = ("check_service", "check_location")


def check_brief(brief: Brief, terms: dict[str, Any]) -> None:
    """Stop if the brief asks for something this project has no terms for."""
    for value, options in ((brief.service, terms["services"]), (brief.country, terms["countries"])):
        if value not in options:
            raise InvalidRequestError(f"Unknown option '{value}'. Choose from: {list(options)}")


def qualify(brief: Brief, findings: list[Finding], completed: list[str]) -> tuple[Status, str]:
    """Apply fixed rules to the evidence. The planner has no say here."""
    if unfinished := [check for check in CHECKS if check not in completed]:
        return Status.INSUFFICIENT_EVIDENCE, f"Stopped before finishing: {', '.join(unfinished)}"
    countries = {finding.value for finding in findings if finding.field == "location"}
    if len(countries) > 1:
        return Status.CONFLICT, f"Sources give different offices: {', '.join(sorted(countries))}"
    missing = []
    if not any(finding.field == "service" for finding in findings):
        missing.append(f"no source shows {brief.service}")
    if not countries:
        missing.append("no source states an office location")
    elif brief.country not in countries:
        missing.append(f"the office is in {countries.pop()}, not {brief.country}")
    if missing:
        reason = "; ".join(missing)
        return Status.INSUFFICIENT_EVIDENCE, reason[0].upper() + reason[1:]
    return Status.AWAITING_REVIEW, "Service and office location both have supporting text"


def summarize(company: Company, findings: list[Finding]) -> str:
    """Build a summary from quotes only, so nothing can be invented."""
    quotes = " ".join(f'{f.field.title()}: "{f.quote}" [{f.source_id}]' for f in findings)
    return f"{company.name}. {quotes}"


def research_company(
    company: Company,
    earlier: list[Company],
    brief: Brief,
    terms: dict[str, Any],
    planner: Planner,
    max_steps: int,
) -> Lead:
    """Check one company. Python limits the steps and decides the result."""
    duplicate = find_duplicate(company, earlier)
    result = f"Same as {duplicate.id}" if duplicate else "No match"
    steps = [Step(tool="check_duplicate", chosen_by="python", result=result)]
    if duplicate:
        reason = f"Same domain or name as {duplicate.id}"
        return Lead(company=company, status=Status.DUPLICATE, reason=reason, steps=steps)

    findings: list[Finding] = []
    completed: list[str] = []
    while len(steps) < max_steps:
        remaining = [check for check in CHECKS if check not in completed]
        if not remaining:
            break
        chosen_by = planner.name
        try:
            check = planner.choose(remaining, completed)
            if check not in remaining:
                raise PlannerError("Check not permitted")
        except PlannerError:
            check, chosen_by = RulesPlanner().choose(remaining, completed), "rules (fallback)"
        if check == "check_service":
            found = find_service(company.sources, brief.service, terms["services"][brief.service])
        else:
            found = find_offices(company.sources, terms["countries"])
        findings += found
        completed.append(check)
        values = ", ".join(sorted({finding.value for finding in found})) or "No evidence"
        steps.append(Step(tool=check, chosen_by=chosen_by, result=values))

    status, reason = qualify(brief, findings, completed)
    steps.append(Step(tool="qualify", chosen_by="python", result=status.value))
    summary = summarize(company, findings) if status is Status.AWAITING_REVIEW else ""
    return Lead(
        company=company,
        status=status,
        reason=reason,
        summary=summary,
        findings=findings,
        steps=steps,
    )


def research_all(
    companies: list[Company],
    brief: Brief,
    terms: dict[str, Any],
    planner: Planner,
    max_steps: int,
) -> list[Lead]:
    """Research companies in order, comparing each with the ones before it."""
    check_brief(brief, terms)
    return [
        research_company(company, companies[:index], brief, terms, planner, max_steps)
        for index, company in enumerate(companies)
    ]
