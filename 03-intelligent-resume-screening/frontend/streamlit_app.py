"""Dashboard home page. Run with: streamlit run frontend/streamlit_app.py"""

import streamlit as st

import api_client
from labels import skills_with

st.set_page_config(page_title="Resume Screening Assistant", layout="wide")
st.title("Resume Screening Assistant")
st.write("Compare resumes with a job description and see the text behind every match.")
st.info("Scores compare words. They do not measure ability, and a person makes every decision.")

labels = {item["id"]: item["label"] for item in api_client.get("/api/skills")["skills"]}
sample = api_client.get("/api/sample")
source = st.radio("Resumes", ["Fictional examples", "Upload files"], horizontal=True)

with st.form("job"):
    title = st.text_input("Job title", sample["job"]["title"])
    description = st.text_area("Job description", sample["job"]["description"])
    required = st.multiselect(
        "Required skills", labels, sample["job"]["required_skills"], format_func=labels.get
    )
    files = []
    if source == "Upload files":
        files = st.file_uploader(
            "Resumes (PDF or Word)", type=["pdf", "docx"], accept_multiple_files=True
        )
        st.caption("Upload only resumes you have permission to use. Files are not saved.")
    submitted = st.form_submit_button("Compare resumes", type="primary")

if submitted:
    resumes = sample["resumes"] if source == "Fictional examples" else []
    progress = st.empty()
    for number, file in enumerate(files, 1):
        progress.write(f"Reading {file.name}")  # Stays visible if this file is refused.
        read = api_client.request(
            "POST", "/api/resumes/upload", files={"file": ("resume", file.getvalue())}
        ).json()
        resumes.append({"id": f"P{number:02d}", "text": read["text"]})
    progress.empty()
    if not resumes:
        st.error("Add at least one resume.")
        st.stop()
    job = {"title": title, "description": description, "required_skills": required}
    results = api_client.post("/api/resumes/match", {"job": job, "resumes": resumes})["results"]
    st.session_state.update(
        results=results,
        texts={resume["id"]: resume["text"] for resume in resumes},
        files={f"P{number:02d}": file.name for number, file in enumerate(files, 1)},
        reviews={},
    )

if results := st.session_state.get("results"):
    st.subheader("Results")
    st.write(f"All {len(results)} resumes are shown, in order of similarity.")
    for index, match in enumerate(results):
        unclear = skills_with(match, "unclear")
        mentioned = len(skills_with(match, "mentioned"))
        lower = [m for m in results[index + 1 :] if len(skills_with(m, "mentioned")) > mentioned]
        if unclear and lower:
            st.warning(
                f"Check {match['id']}: its score is higher than {lower[0]['id']}, but the text on "
                f"{', '.join(unclear)} may describe a plan or a gap."
            )
    st.dataframe(
        [
            {
                "Resume": match["id"],
                "Similarity": match["similarity"],
                "Mentioned": ", ".join(skills_with(match, "mentioned")) or "None",
                "Unclear": ", ".join(skills_with(match, "unclear")) or "None",
                "Not found": ", ".join(skills_with(match, "not_found")) or "None",
            }
            for match in results
        ],
        hide_index=True,
        column_config={
            "Similarity": st.column_config.ProgressColumn(format="%.3f", min_value=0, max_value=1)
        },
    )
    if names := st.session_state["files"]:
        with st.expander("Which file is which?"):
            st.dataframe([{"Resume": k, "File": v} for k, v in names.items()], hide_index=True)
    st.page_link("pages/1_review_and_export.py", label="Read the evidence and record decisions")
