"""See how the suggestion changes with the inputs."""

import streamlit as st

import api_client
import charts

st.set_page_config(page_title="Try an example")
st.title("Try an example")
st.write("Use made-up values. Do not enter details about a real student.")

grade = st.slider("First-period grade", 0, 20, 9)
failures = st.slider("Past class failures", 0, 3, 0)
result = api_client.post("/api/predict", {"first_grade": grade, "failures": failures})

answer = {True: "Suggest a check-in", False: "No check-in suggested"}
left, right = st.columns(2)
left.metric(charts.NAMES[result["model"]], answer[result["suggest_check_in"]])
right.metric("Grade rule", answer[result["grade_rule_suggests_check_in"]])
st.write(f"Model score: **{result['model_score']:.2f}** (a check-in is suggested above 0.50)")
st.caption(result["note"])
