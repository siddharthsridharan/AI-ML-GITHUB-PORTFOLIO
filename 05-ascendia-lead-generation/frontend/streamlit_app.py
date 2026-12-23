"""Dashboard home page. Run with: streamlit run frontend/streamlit_app.py"""

import httpx
import streamlit as st

import api_client

st.set_page_config(page_title="B2B Lead Research Pipeline", layout="wide")
st.title("B2B Lead Research Pipeline")
st.write("Organize company records into scored, deduplicated leads ready for human review.")
st.warning(
    "Use only data you are allowed to process. A valid format does not mean a contact is verified."
)

try:
    health = api_client.get("/api/health")
    st.success(f"API is running. Build stage: {health['stage']}")
except httpx.HTTPError:
    st.error("The API is not reachable. Start it with: uvicorn api.main:app --reload")
