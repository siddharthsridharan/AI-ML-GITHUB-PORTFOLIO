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
# Words for other businesses. "To structural engineering firms" describes customers.
BUSINESSES = (
    r"(?:companies|company|firms?|businesses|business|consultancies|consultancy|consultants?|"
    r"contractors?|practices?|teams?|departments?|professionals|engineers|clients?|customers?|"
    r"sector|industry|market)"
)
# Things sold for a service, which are not the service itself.
PRODUCTS = (
    r"(?:software|tools?|apps?|platforms?|products?|equipment|materials?|supplies|books?|"
    r"courses?|training|recruitment|staffing|jobs?)"
)
# Wording before a service that points to a customer or supplier.
OTHER_PARTY = (
    r"\b(?:to|for|with|from|serves?|serving|supports?|supporting|helps?|helping|advises?|advising|"
    r"supply|supplies|supplying|customers|clients|suppliers|partners)\b"
)
# "Our structural engineering team" and "with a structural engineering team" are the company.
ITSELF = r"\b(?:our|be|being|become|as|with an?)\b"
# Captures what follows "office in" or "office:", so a customer's location is not enough.
OFFICE = re.compile(
    r"\boffices?\s*(?::|(?:is |are )?(?:located |based )?(?:in|at)\b)\s*(.+)", re.IGNORECASE
)


def split_sentences(text: str) -> list[str]:
    """Split text at sentence endings while keeping each quote exact."""
    return [part.strip() for part in re.split(r"(?<=[.!?;])\s+|\n+", text) if part.strip()]


def _mentions(phrase: str, text: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", text) is not None


def _offers(phrase: str, sentence: str) -> bool:
    """Return whether a sentence names a service other than as a customer's or a product's."""
    for match in re.finditer(rf"(?<!\w){re.escape(phrase)}(?!\w)", sentence, re.IGNORECASE):
        before, after = sentence[: match.start()], sentence[match.end() :]
        if re.match(rf"\s+{PRODUCTS}\b", after, re.IGNORECASE):
            continue
        # Look only at the few words just before the service, within the same part of the sentence.
        nearby = re.search(rf"{OTHER_PARTY}(?:\s+[\w'-]+){{0,4}}\s+$", before, re.IGNORECASE)
        other = nearby and not re.search(ITSELF, nearby.group(), re.IGNORECASE)
        if other and re.match(rf"\s+{BUSINESSES}\b", after, re.IGNORECASE):
            continue
        return True
    return False


def find_service(sources: list[SourceLine], service: str, phrases: list[str]) -> list[Finding]:
    """Return sentences that say the company currently offers the service."""
    return [
        Finding(field="service", value=service, quote=sentence, source_id=source.id)
        for source in sources
        for sentence in split_sentences(source.text)
        if any(_offers(phrase, sentence) for phrase in phrases) and not UNCERTAIN.search(sentence)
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
