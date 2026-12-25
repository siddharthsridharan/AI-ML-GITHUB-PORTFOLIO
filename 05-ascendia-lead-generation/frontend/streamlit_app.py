"""Dashboard home page. Run with: streamlit run frontend/streamlit_app.py"""

import streamlit as st

import api_client
from labels import STATUS

st.set_page_config(page_title="B2B Lead Research Assistant", layout="wide")
st.title("B2B Lead Research Assistant")
st.write("Check company claims against source text, then let a person decide.")
st.warning("The included companies are fictional.")

options = api_client.get("/api/research/options")
with st.form("brief"):
    left, middle, right = st.columns(3)
    service = left.selectbox("Service", options["services"])
    country = middle.selectbox("Office location", options["countries"])
    planner = right.selectbox(
        "Next check chosen by",
        ["rules", "ollama"],
        format_func={"rules": "Rules", "ollama": "Local AI model (optional)"}.get,
    )
    if st.form_submit_button("Start research", type="primary"):
        brief = {"service": service, "country": country, "planner": planner}
        st.session_state["run_id"] = api_client.post("/api/research/start", brief)["id"]

if run_id := st.session_state.get("run_id"):
    run = api_client.get(f"/api/research/{run_id}")
    leads = api_client.get(f"/api/leads?run_id={run_id}")["leads"]
    st.subheader(f"{run['brief']['service'].capitalize()}, {run['brief']['country']}")
    tiles = st.columns(len(STATUS))
    for tile, (status, label) in zip(tiles, STATUS.items(), strict=True):
        tile.metric(label, run["counts"].get(status, 0))
    st.dataframe(
        [
            {
                "ID": lead["company"]["id"],
                "Company": lead["company"]["name"],
                "Status": STATUS[lead["status"]],
                "Reason": lead["reason"],
            }
            for lead in leads
        ],
        hide_index=True,
    )
    with st.expander("Agent activity"):
        st.dataframe(
            [
                {"Company": lead["company"]["id"], "Step": number, **step}
                for lead in leads
                for number, step in enumerate(lead["steps"], 1)
            ],
            hide_index=True,
        )
    st.page_link("pages/1_review_and_export.py", label="Review and export these leads")
