"""Results page. Run with: streamlit run frontend/streamlit_app.py"""

import streamlit as st

import charts
from common import NOTICE, read_report

st.set_page_config(page_title="Chest X-ray Image Classification", layout="wide")
st.title("Chest X-ray Image Classification")
st.write("Can a small neural network tell two groups of public X-ray images apart?")
st.warning(NOTICE)

results = read_report("results")
seed = str(results["dashboard_seed"])
val, test = results["val"], results["test"]
cnn_val, cnn_test = val["cnn"][seed], test["cnn"][seed]

st.subheader("The model looked much better before the final test")
first, second, third = st.columns(3)
first.metric("Balanced accuracy, validation", f"{cnn_val['balanced_accuracy']:.1%}")
second.metric("Balanced accuracy, test", f"{cnn_test['balanced_accuracy']:.1%}")
normal = cnn_test["true_normal"] + cnn_test["false_alarms"]
third.metric("Normal test images wrongly flagged", f"{cnn_test['false_alarms']} of {normal}")

left, right = st.columns(2)
with left:
    st.markdown("**Images recognised correctly**")
    st.plotly_chart(charts.recognised(cnn_val, cnn_test), config={"displayModeBar": False})
with right:
    name = st.radio("Prediction counts", ["Test", "Validation"], horizontal=True)
    st.plotly_chart(
        charts.confusion(cnn_test if name == "Test" else cnn_val),
        config={"displayModeBar": False},
    )

st.subheader("Is the CNN better than a simple model?")
simple = test["logistic_regression"]["balanced_accuracy"]
beaten = sum(row["balanced_accuracy"] < simple for row in test["cnn"].values())
st.write(
    f"On the test images, logistic regression scored higher than {beaten} of the "
    f"{len(test['cnn'])} CNN runs."
)
rows = {
    "Always answer pneumonia": (val["always_pneumonia"], test["always_pneumonia"]),
    "Logistic regression": (val["logistic_regression"], test["logistic_regression"]),
    **{f"CNN, run {i}": (val["cnn"][s], test["cnn"][s]) for i, s in enumerate(val["cnn"], 1)},
}
st.dataframe(
    [
        {
            "Model": model,
            "Validation balanced accuracy": f"{before['balanced_accuracy']:.3f}",
            "Test balanced accuracy": f"{after['balanced_accuracy']:.3f}",
            "Test false alarms": after["false_alarms"],
            "Test pneumonia missed": after["missed_pneumonia"],
        }
        for model, (before, after) in rows.items()
    ],
    hide_index=True,
)
st.caption("The five CNN runs differ only in their random starting point. The charts show run 1.")
