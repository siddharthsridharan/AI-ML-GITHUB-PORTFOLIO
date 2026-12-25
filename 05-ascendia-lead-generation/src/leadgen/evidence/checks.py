"""Find exact source text that supports a service or an office location."""

from __future__ import annotations

import re

from leadgen.schemas import Finding, SourceLine

# A sentence with one of these words does not show a current fact.
UNCERTAIN = re.compile(
    r"\b(no|not|never|without|former|formerly|previously|closed|plan|plans|planning|planned|"
    r"future|soon|will|hope|hopes)\b|n't\b",
    re.IGNORECASE,
)
# Captures what follows "office in" or "office:", so a customer's location is not enough.
OFFICE = re.compile(
    r"\boffices?\s*(?::|(?:is |are )?(?:located |based )?(?:in|at)\b)\s*(.+)", re.IGNORECASE
)


def split_sentences(text: str) -> list[str]:
    """Split text at sentence endings while keeping each quote exact."""
    return [part.strip() for part in re.split(r"(?<=[.!?;])\s+|\n+", text) if part.strip()]


def _mentions(phrase: str, text: str, flags: int = 0) -> bool:
    return re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", text, flags) is not None


def find_service(sources: list[SourceLine], service: str, phrases: list[str]) -> list[Finding]:
    """Return sentences that say the company currently offers the service."""
    return [
        Finding(field="service", value=service, quote=sentence, source_id=source.id)
        for source in sources
        for sentence in split_sentences(source.text)
        if any(_mentions(phrase, sentence, re.IGNORECASE) for phrase in phrases)
        and not UNCERTAIN.search(sentence)
    ]


def find_offices(sources: list[SourceLine], countries: dict[str, list[str]]) -> list[Finding]:
    """Return every country where a sentence says the company has an office."""
    findings = []
    for source in sources:
        for sentence in split_sentences(source.text):
            office = OFFICE.search(sentence)
            if office is None or UNCERTAIN.search(sentence):
                continue
            for country, places in countries.items():
                if any(_mentions(place, office.group(1)) for place in places):
                    findings.append(
                        Finding(
                            field="location", value=country, quote=sentence, source_id=source.id
                        )
                    )
    return findings
