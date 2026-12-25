"""Tests for human review."""

import pytest

from leadgen.errors import NotFoundError, ReviewError
from leadgen.storage.lead_store import LeadStore


@pytest.fixture
def store(tmp_path):
    return LeadStore(tmp_path / "leads.db")


@pytest.fixture
def saved(store, brief, leads):
    return store.save_run(brief, "rules", list(leads.values()))


def test_approval_records_the_reviewer(store, saved):
    lead = store.decide(f"{saved}-A01", True, "SR", "Checked")
    assert (lead["status"], lead["reviewer"], lead["note"]) == ("approved", "SR", "Checked")
    assert lead["decided_at"]


@pytest.mark.parametrize("company", ["A02", "A03", "A04", "A05"])
def test_incomplete_leads_cannot_be_approved(store, saved, company):
    with pytest.raises(ReviewError, match="cannot be approved"):
        store.decide(f"{saved}-{company}", True, "SR", "")
    assert store.get_lead(f"{saved}-{company}")["reviewer"] is None


def test_decision_cannot_be_changed(store, saved):
    store.decide(f"{saved}-A01", False, "SR", "")
    with pytest.raises(ReviewError):
        store.decide(f"{saved}-A01", True, "SR", "")


def test_data_survives_a_restart(store, saved):
    assert LeadStore(store.path).get_run(saved)["counts"]["awaiting_review"] == 1


def test_missing_lead_is_reported(store):
    with pytest.raises(NotFoundError):
        store.decide("missing", True, "SR", "")
