"""Compare evidence, record decisions and export them."""

import streamlit as st

import api_client
from labels import DECISIONS, EVIDENCE, skills_with

st.set_page_config(page_title="Review and export", layout="wide")
st.title("Review and export")
results = st.session_state.get("results")
if not results:
    st.info("Compare resumes on the home page first.")
    st.stop()

reviews = st.session_state["reviews"]
matches = {match["id"]: match for match in results}


def show(match: dict) -> None:
    """Display the evidence and full text for one resume."""
    st.subheader(match["id"])
    st.write(f"Similarity: {match['similarity']:.3f}")
    for item in match["skills"]:
        st.write(f"**{item['label']}: {EVIDENCE[item['status']]}**")
        for quote in item["quotes"]:
            st.text(quote)
    with st.expander("Full text"):
        st.text(st.session_state["texts"][match["id"]])


chosen = st.selectbox("Resume", matches)
others = [None, *(key for key in matches if key != chosen)]
other = st.selectbox("Compare with", others, format_func=lambda key: key or "No comparison")
left, right = st.columns(2)
with left:
    show(matches[chosen])
if other:
    with right:
        show(matches[other])

st.divider()
st.subheader(f"Your decision on {chosen}")
with st.form(f"review-{chosen}", clear_on_submit=True):
    decision = st.radio("Decision", DECISIONS, index=None, format_func=DECISIONS.get)
    reviewer = st.text_input("Your name or initials")
    reason = st.text_input("Reason, based on the text")
    if st.form_submit_button("Save decision", type="primary"):
        if decision and reviewer.strip() and reason.strip():
            match = matches[chosen]
            reviews[chosen] = {
                "id": chosen,
                "similarity": match["similarity"],
                **{status: skills_with(match, status) for status in EVIDENCE},
                "decision": decision,
                "reviewer": reviewer.strip(),
                "reason": reason.strip(),
            }
        else:
            st.error("Choose a decision, then add your name and a reason.")

if reviews:
    st.subheader("Saved decisions")
    st.dataframe(
        [
            {
                "Resume": review["id"],
                "Decision": DECISIONS[review["decision"]],
                "Reviewer": review["reviewer"],
                "Reason": review["reason"],
            }
            for review in reviews.values()
        ],
        hide_index=True,
    )
    for column, kind, name in zip(st.columns(2), ("xlsx", "csv"), ("Excel", "CSV"), strict=True):
        payload = {"reviews": list(reviews.values()), "format": kind}
        content = api_client.request("POST", "/api/resumes/export", json=payload).content
        column.download_button(f"Download {name}", content, f"resume_reviews.{kind}")
st.caption("Decisions stay in this browser session until you download them.")
