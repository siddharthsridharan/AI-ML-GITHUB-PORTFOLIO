"""Classify one image from the public test set."""

import streamlit as st

from common import CREDIT, NOTICE, enlarge, predicted_label, test_images
from health_risk.data.load_data import LABELS

st.set_page_config(page_title="Sample images", layout="wide")
st.title("Classify a sample image")
st.warning(NOTICE)
images, labels, scores = test_images()

number = st.number_input("Test image number", 1, len(images), 1) - 1
left, right = st.columns([1, 2])
left.image(enlarge(images[number], 12), caption=f"Test image {number + 1}")
with right:
    actual, predicted = LABELS[labels[number]], predicted_label(scores[number])
    st.metric("Model's answer", predicted)
    st.metric("Dataset label", actual)
    st.metric("Pneumonia score", f"{scores[number]:.3f}")
    st.write("The answer matches the label." if actual == predicted else "The answer is wrong.")
    st.write("A score of 0.5 or more counts as pneumonia. It is not the chance of being ill.")
st.caption(f"{CREDIT} You cannot upload your own images.")
