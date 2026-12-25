"""Look at the images that the model got wrong."""

import numpy as np
import streamlit as st

from common import CREDIT, enlarge, test_images
from health_risk.evaluation.metrics import THRESHOLD

SHOWN = 12

st.set_page_config(page_title="Mistakes", layout="wide")
st.title("Where the model goes wrong")
images, labels, scores = test_images()
flagged = scores >= THRESHOLD
groups = {
    "False alarms": np.flatnonzero(flagged & (labels == 0)),
    "Missed pneumonia": np.flatnonzero(~flagged & (labels == 1)),
}
name = st.radio(
    "Mistake", groups, format_func=lambda key: f"{key} ({len(groups[key])})", horizontal=True
)
chosen = groups[name]
if not len(chosen):
    st.write("The model made no mistakes of this kind.")
    st.stop()

# Largest errors first: a high score is worst for normal images, a low score for pneumonia.
chosen = chosen[np.argsort(np.abs(scores[chosen] - labels[chosen]))[::-1]]
sure = int((np.abs(scores[chosen] - labels[chosen]) > 0.9).sum())
st.write(f"In {sure} of these {len(chosen)} mistakes, the score was off by more than 0.9.")
st.write(f"Showing the {min(SHOWN, len(chosen))} largest errors, with their pneumonia scores.")
for start in range(0, min(SHOWN, len(chosen)), 6):
    for column, index in zip(st.columns(6), chosen[start : start + 6], strict=False):
        column.image(enlarge(images[index]), caption=f"No. {index + 1}: {scores[index]:.3f}")
st.caption(CREDIT)
