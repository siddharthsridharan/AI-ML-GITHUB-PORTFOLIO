"""Dashboard home page. Run with: streamlit run frontend/streamlit_app.py"""

import httpx
import streamlit as st

import api_client

st.set_page_config(page_title="Health Risk Prediction", layout="wide")
st.title("Health Risk Prediction")
st.write("An educational prototype for estimating health risk from documented tabular data.")
st.warning("Educational prototype. Not a medical device or a diagnosis.")

try:
    health = api_client.get("/api/health")
    st.success(f"API is running. Build stage: {health['stage']}")
except httpx.HTTPError:
    st.error("The API is not reachable. Start it with: uvicorn api.main:app --reload")
