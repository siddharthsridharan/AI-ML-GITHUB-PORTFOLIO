"""Explain the network and show how it was trained."""

import streamlit as st

import charts
from common import read_report
from health_risk.models.cnn import build_cnn, describe_layers

st.set_page_config(page_title="How it works", layout="wide")
st.title("How the network works")
st.write("An image goes through these layers from top to bottom.")

PURPOSE = {
    "conv_1": "Slides 16 small filters over the image to find edges and spots",
    "pool_1": "Keeps the strongest value in each 2 x 2 square, which halves the size",
    "conv_2": "Combines those patterns into 32 larger ones",
    "pool_2": "Halves the size again",
    "flatten": "Puts all values in one row",
    "dropout": "Hides 30% of values during training, so the model relies less on any one",
    "output": "Softmax turns the result into two scores that add up to 1",
}
layers = describe_layers(build_cnn())
st.dataframe(
    [
        {
            "Layer": row["type"],
            "Output size": row["output"],
            "Learned values": row["parameters"],
            "What it does": PURPOSE[row["layer"]],
        }
        for row in layers
    ],
    hide_index=True,
)
st.write(f"The network learns {sum(row['parameters'] for row in layers):,} values in total.")

st.subheader("Training history")
history = read_report("history")
run = st.selectbox("Run", list(history), format_func=lambda s: f"Run {list(history).index(s) + 1}")
st.plotly_chart(charts.training_history(history[run]), config={"displayModeBar": False})
losses = history[run]["validation_loss"]
best = losses.index(min(losses))
st.write(
    f"An epoch is one pass over the training images. The version from epoch {best + 1} was kept, "
    "because it had the lowest validation loss."
)
