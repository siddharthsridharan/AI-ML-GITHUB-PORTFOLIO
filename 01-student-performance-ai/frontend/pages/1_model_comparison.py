"""Compare the measured results of each method."""

import pandas as pd
import streamlit as st

import api_client
import charts

st.set_page_config(page_title="Model comparison", layout="wide")
st.title("Model comparison")
result = api_client.get("/api/models/compare")
rows = result["models"]
st.write(f"Every method was tested on the same held-out students ({result['method']}).")

columns = {
    "model": "Method",
    "f1": "F1",
    "recall": "Recall",
    "precision": "Precision",
    "students_flagged": "Students flagged",
    "correctly_flagged": "Correctly flagged",
    "missed": "Missed",
}
table = pd.DataFrame(rows).assign(model=lambda data: data["model"].map(charts.NAMES))
decimals = st.column_config.NumberColumn(format="%.3f")
st.dataframe(
    table[list(columns)].rename(columns=columns),
    hide_index=True,
    column_config={"F1": decimals, "Recall": decimals, "Precision": decimals},
)

st.subheader("Who would each method flag?")
st.plotly_chart(charts.flagged_students(rows))

rule = next(row for row in rows if row["model"] == "grade_rule")
best = next(row for row in rows if row["model"] == result["selected_model"])
st.write(
    f"The grade rule finds **{rule['correctly_flagged']}** students who finished below 10 and "
    f"flags **{rule['students_flagged']}** in total. {charts.NAMES[best['model']]} finds "
    f"**{best['correctly_flagged']}** and flags **{best['students_flagged']}**. "
    "The better choice depends on how many check-ins tutors have time for."
)

st.subheader(f"What {charts.NAMES[best['model']]} relies on")
st.plotly_chart(charts.importance(api_client.get("/api/models/importance")["feature_importance"]))
st.caption(
    "A value of 0 means shuffling that input did not change F1. "
    "This shows what the model uses, not what causes a low grade."
)

report = api_client.request("GET", "/api/reports/export")
st.download_button("Download results (CSV)", report.content, "model_comparison.csv", "text/csv")
