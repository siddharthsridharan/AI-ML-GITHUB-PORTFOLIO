"""Dashboard home page. Run with: streamlit run frontend/streamlit_app.py"""

import httpx
import streamlit as st

import api_client

st.set_page_config(page_title="Student Performance Prediction", layout="wide")
st.title("Student Performance Prediction")
st.write("Predict a defined student performance category and explain the factors behind it.")
st.warning("Predictions support educators. They are not labels of student ability.")

try:
    health = api_client.get("/api/health")
    st.success(f"API is running. Build stage: {health['stage']}")
except httpx.HTTPError:
    st.error("The API is not reachable. Start it with: uvicorn api.main:app --reload")
