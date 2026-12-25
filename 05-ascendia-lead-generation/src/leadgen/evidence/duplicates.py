"""Find companies that appear more than once."""

from __future__ import annotations

import re

from leadgen.schemas import Company

LEGAL_SUFFIX = re.compile(r"\b(ltd|limited|llp|llc|inc|plc|pvt|private limited)\b\.?")


def normalize_domain(website: str) -> str:
    """Reduce a web address to its domain, for example ``www.a.example/x`` to ``a.example``."""
    host = re.sub(r"^[a-z]+://", "", website.strip().lower())
    host = re.split(r"[/?#:]", host, maxsplit=1)[0]
    return host.removeprefix("www.").rstrip(".")


def normalize_name(name: str) -> str:
    """Remove case, punctuation and legal endings such as Ltd."""
    without_suffix = LEGAL_SUFFIX.sub(" ", name.lower())
    return " ".join(re.findall(r"\w+", without_suffix))


def find_duplicate(company: Company, earlier: list[Company]) -> Company | None:
    """Return the earlier company with the same domain or name, if there is one."""
    domain, name = normalize_domain(company.website), normalize_name(company.name)
    for other in earlier:
        if domain and domain == normalize_domain(other.website):
            return other
        if name and name == normalize_name(other.name):
            return other
    return None
