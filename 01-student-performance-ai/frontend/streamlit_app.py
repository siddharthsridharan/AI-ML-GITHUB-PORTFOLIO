"""Dashboard home page. Run with: streamlit run frontend/streamlit_app.py"""

import pandas as pd
import streamlit as st

import api_client
import charts

st.set_page_config(page_title="Student Performance Prediction", layout="wide")
st.title("Student Performance Prediction")
st.write(
    "Can a first-period grade and past failures show who may finish the year below 10 out of 20?"
)
st.info("Results support a conversation with a tutor. They are not labels of student ability.")

data = api_client.get("/api/analytics/summary")
students, below = data["students"], data["below_pass_mark"]
left, middle, right = st.columns(3)
left.metric("Students in the public dataset", students)
middle.metric("Finished below 10", below)
right.metric("Share below 10", f"{below / students:.1%}")

left, right = st.columns(2)
with left:
    st.subheader("Final grades")
    st.plotly_chart(charts.grade_distribution(data["final_grade_counts"]))
with right:
    st.subheader("Low first grades often lead to low final grades")
    st.plotly_chart(charts.share_by_first_grade(data["by_first_grade"]))

with st.expander("View as tables"):
    left, right = st.columns(2)
    counts = pd.Series(data["final_grade_counts"], name="Students").rename_axis("Final grade")
    left.dataframe(counts.reset_index(), hide_index=True)
    right.dataframe(pd.DataFrame(data["by_first_grade"]), hide_index=True)

st.caption(
    "Data: P. Cortez (2008), Student Performance, UCI Machine Learning Repository, CC BY 4.0. "
    "Portuguese-language course records."
)
