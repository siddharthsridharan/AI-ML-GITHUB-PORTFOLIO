"""Inspect evidence, record a decision and export approved leads."""

import streamlit as st

import api_client
from labels import STATUS

st.set_page_config(page_title="Review and export", layout="wide")
st.title("Review and export")
run_id = st.session_state.get("run_id")
if not run_id:
    st.info("Start research on the home page first.")
    st.stop()

leads = {lead["id"]: lead for lead in api_client.get(f"/api/leads?run_id={run_id}")["leads"]}


def describe(lead_id: str) -> str:
    """Name a lead in the drop-down list."""
    company = leads[lead_id]["company"]
    return f"{company['id']} {company['name']}: {STATUS[leads[lead_id]['status']]}"


lead = leads[st.selectbox("Lead", leads, format_func=describe)]
st.write(f"**{STATUS[lead['status']]}.** {lead['reason']}")

left, right = st.columns(2)
with left:
    st.subheader("Evidence found")
    for finding in lead["findings"]:
        st.write(f"**{finding['field'].title()}: {finding['value']}** ({finding['source_id']})")
        st.text(finding["quote"])
    if not lead["findings"]:
        st.write("None")
with right:
    st.subheader("All source text")
    for source in lead["company"]["sources"]:
        st.write(f"**{source['id']}**")
        st.text(source["text"])

if lead["status"] in ("approved", "rejected"):
    st.write(f"{STATUS[lead['status']]} by {lead['reviewer']} at {lead['decided_at']}")
else:
    st.subheader("Your decision")
    reviewer = st.text_input("Your name or initials")
    note = st.text_input("Note (optional)")
    ready = lead["status"] == "awaiting_review"
    approve, reject = st.columns(2)
    decision = {"reviewer": reviewer, "note": note}
    if approve.button("Approve", type="primary", disabled=not (ready and reviewer.strip())):
        api_client.post(f"/api/leads/{lead['id']}/approve", decision)
        st.rerun()
    if reject.button("Reject", disabled=not reviewer.strip()):
        api_client.post(f"/api/leads/{lead['id']}/reject", decision)
        st.rerun()
    if not ready:
        st.caption("This lead cannot be approved because its evidence is not complete.")

st.divider()
if any(item["status"] == "approved" for item in leads.values()):
    workbook = api_client.request("GET", f"/api/leads/export?run_id={run_id}").content
    st.download_button("Download approved leads (Excel)", workbook, "approved_leads.xlsx")
else:
    st.caption("Approve a lead to download an Excel file.")
