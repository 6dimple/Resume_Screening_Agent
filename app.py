import os
import json
import tempfile

import pandas as pd
import streamlit as st

from utils.pdf_reader import read_all_resumes
from utils.scorer import calculate_similarity
from utils.gemini import analyze_resume
from utils.parser import parse_llm_response
from prompts import SYSTEM_PROMPT

st.set_page_config(
    page_title="AI Resume Screening Agent",
    layout="wide"
)

st.title("📄 AI Resume Screening Agent")
st.write("Upload a Job Description and multiple resumes.")

# Upload JD
jd_file = st.file_uploader(
    "Upload Job Description (.txt)",
    type=["txt"]
)

# Upload resumes
resume_files = st.file_uploader(
    "Upload Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("Screen Resumes"):

    if jd_file is None:
        st.error("Please upload a Job Description.")
        st.stop()

    if not resume_files:
        st.error("Please upload at least one resume.")
        st.stop()

    # Read JD
    job_description = jd_file.read().decode("utf-8")

    # Temporary folder for uploaded resumes
    temp_folder = tempfile.mkdtemp()

    for uploaded_file in resume_files:

        save_path = os.path.join(temp_folder, uploaded_file.name)

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

    resumes = read_all_resumes(temp_folder)

    results = []

    progress = st.progress(0)

    total = len(resumes)

    for i, (filename, resume_text) in enumerate(resumes.items()):

        similarity = calculate_similarity(
            job_description,
            resume_text
        )

        llm_output = analyze_resume(
            SYSTEM_PROMPT,
            job_description,
            resume_text
        )

        parsed = parse_llm_response(llm_output)

        matching = parsed.get("matching_skills", [])
        missing = parsed.get("missing_skills", [])

        experience = parsed.get("experience_score", 0)
        education = parsed.get("education_score", 0)

        if len(matching) + len(missing) == 0:
            skill_score = 0
        else:
            skill_score = (
                len(matching)
                /
                (len(matching) + len(missing))
            ) * 100

        final_score = (
            similarity * 0.4 +
            skill_score * 0.3 +
            experience * 0.2 +
            education * 0.1
        )

        results.append({
            "Resume": filename,
            "Similarity": round(similarity, 2),
            "Skill Score": round(skill_score, 2),
            "Experience": experience,
            "Education": education,
            "Final Score": round(final_score, 2),
            "Recommendation": parsed.get("recommendation", ""),
            "Reason": parsed.get("reason", "")
        })

        progress.progress((i + 1) / total)

    df = pd.DataFrame(results)

    df = df.sort_values(
        by="Final Score",
        ascending=False
    )

    st.success("Screening Complete!")

    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False)

    st.download_button(
        "Download CSV",
        csv,
        "results.csv",
        "text/csv"
    )

    json_data = df.to_json(
        orient="records",
        indent=4
    )

    st.download_button(
        "Download JSON",
        json_data,
        "results.json",
        "application/json"
    )