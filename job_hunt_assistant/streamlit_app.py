import os
import sys

# Ensure flat imports and relative paths (data/) work regardless of launch directory
_here = os.path.dirname(os.path.abspath(__file__))
if _here not in sys.path:
    sys.path.insert(0, _here)
os.chdir(_here)

# Ensure the data output directory exists
os.makedirs(os.path.join(_here, "data", "cover_letters"), exist_ok=True)

import streamlit as st
from usajobs_api import fetch_usajobs
from orchestrator import run_pipeline

st.set_page_config(page_title="AI Job Hunt Assistant", layout="centered")

st.title("AI Job Hunt Assistant")
st.markdown("Use AI agents to analyze jobs, tailor your resume, and write outreach messages — all from one interface.")

_resume_default = ""
_resume_path = os.path.join(os.path.dirname(__file__), "data", "sample_resume.txt")
if os.path.exists(_resume_path):
    with open(_resume_path) as f:
        _resume_default = f.read()

# Input fields
keyword = st.text_input("Job Keyword", "business analyst")
location = st.text_input("Location", "New York")
resume_text = st.text_area("Paste Your Resume", value=_resume_default, height=200)
user_bio = st.text_area("Short Bio (for outreach tone)", "I’m a data professional passionate about public service.")

# if st.button("Run Job Hunt Assistant"):
#     if not resume_text.strip():
#         st.warning("Please paste your resume before running the workflow.")
#     else:
#         with st.spinner("Running AI agents..."):
#             job_posts = fetch_usajobs(keyword, location)
#             if not job_posts:
#                 st.error("No job postings found for this search.")
#             else:
#                 job = job_posts[0]
#                 result = run_pipeline(job)
#                 st.success("✅ Agents completed their tasks!")
#                 st.markdown("---")
#                 st.markdown("### 📝 Agent Results")
#                 st.markdown(result)

if st.button("Search Jobs"):
    job_posts = fetch_usajobs(keyword, location, results_per_page=5)
    if not job_posts:
        st.error("No job postings found for this search.")
    else:
        st.session_state["jobs"] = job_posts
        st.success("Jobs fetched! Select the ones you'd like to apply for.")

if "jobs" in st.session_state:
    selected_indexes = []
    st.markdown("### Select Jobs to Apply For:")
    for i, job in enumerate(st.session_state["jobs"]):
        job_data = job['MatchedObjectDescriptor']
        title = job_data.get('PositionTitle', 'Unknown Title')
        org = job_data.get('OrganizationName', 'Unknown Agency')
        checkbox = st.checkbox(f"{title} — {org}", key=f"job_{i}")
        if checkbox:
            selected_indexes.append(i)

    if st.button("Apply to Selected Jobs"):
        if not selected_indexes:
            st.warning("Please select at least one job.")
        elif not resume_text.strip():
            st.warning("Please paste your resume before applying.")
        else:
            for i in selected_indexes:
                job_data = st.session_state["jobs"][i]['MatchedObjectDescriptor']
                with st.spinner(f"Applying to: {job_data.get('PositionTitle')}"):
                    result = run_pipeline(job_data, resume_text, user_bio)
                    st.markdown("---")
                    st.markdown(f"### The reach-out message for: {job_data.get('PositionTitle')}")
                    st.markdown(result)