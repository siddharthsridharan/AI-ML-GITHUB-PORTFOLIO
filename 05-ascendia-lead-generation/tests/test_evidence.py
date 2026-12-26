"""Tests for evidence and duplicate checks."""

import pytest

from leadgen.evidence.checks import find_offices, find_service
from leadgen.evidence.duplicates import find_duplicate, normalize_domain, normalize_name

SERVICE = "structural engineering"


def services(company, terms):
    return find_service(company.sources, SERVICE, terms["services"][SERVICE])


def offices(company, terms):
    return [finding.value for finding in find_offices(company.sources, terms["countries"])]


def test_quote_is_exact_source_text(make_company, terms):
    text = "We build homes. We offer Structural Engineering across the north."
    finding = services(make_company(text), terms)[0]
    assert finding.quote == "We offer Structural Engineering across the north."
    assert finding.quote in text
    assert finding.source_id == "S1"


@pytest.mark.parametrize(
    "text",
    [
        "We do not offer structural engineering.",
        "We don't offer structural engineering.",
        "We are planning to add structural engineering.",
        "Formerly a structural engineering firm.",
        "We sell furniture.",
        "We sell software to structural engineering companies.",
        "We supply steel for structural engineering firms.",
        "We support leading UK structural engineering teams.",
        "Our clients are structural engineering firms.",
        "We sell structural engineering software.",
    ],
)
def test_unsupported_service_is_not_evidence(make_company, terms, text):
    assert services(make_company(text), terms) == []


@pytest.mark.parametrize(
    "text",
    [
        "We are a structural engineering firm.",
        "We provide structural engineering to construction companies.",
        "We are known for our structural engineering team.",
        "We are proud to be a structural engineering company.",
        "We are a consultancy with a structural engineering team.",
        "We sell structural engineering software and offer structural engineering.",
    ],
)
def test_company_offering_the_service_is_evidence(make_company, terms, text):
    assert len(services(make_company(text), terms)) == 1


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Our office is in Leeds, UK.", ["United Kingdom"]),
        ("Head office: Austin, United States.", ["United States"]),
        ("We serve UK customers from our office in Austin.", ["United States"]),
        ("We have customers in the United Kingdom.", []),
        ("We will open an office in London.", []),
        ("Contact us at our office in person.", []),
    ],
)
def test_office_location(make_company, terms, text, expected):
    assert offices(make_company(text), terms) == expected


@pytest.mark.parametrize(
    "website",
    ["a.example", "www.a.example", "https://WWW.a.example/about?x=1", "http://a.example:80"],
)
def test_domains_are_normalized(website):
    assert normalize_domain(website) == "a.example"


def test_names_ignore_legal_endings():
    assert normalize_name("Harbourline Ltd.") == normalize_name("HARBOURLINE Limited")


def test_empty_websites_are_not_duplicates(make_company):
    first, second = make_company("x", name="One"), make_company("x", name="Two")
    assert find_duplicate(second, [first]) is None
