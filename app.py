import streamlit as st
import pandas as pd
import numpy as np
import json
import os

from pdfminer.high_level import extract_text
from fuzzywuzzy import fuzz

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Digital Footprint Analyzer",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI Digital Footprint Analyzer")
st.markdown(
    "Analyze Resume, LinkedIn Profile and GitHub Portfolio using AI"
)

# =====================================================
# LOAD SKILLS
# =====================================================

@st.cache_data
def load_skills():

    if not os.path.exists("skills.json"):
        return []

    with open(
        "skills.json",
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    return data["skills"]

skills = load_skills()

# =====================================================
# USER INPUT
# =====================================================

st.header("📄 Upload & Profile Details")

resume_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

linkedin_text = st.text_area(
    "Paste LinkedIn About Section",
    height=150
)

github_text = st.text_area(
    "Paste GitHub Bio / Projects Description",
    height=150
)

# =====================================================
# SKILL DETECTION
# =====================================================

def detect_skills(text):

    found_skills = []

    text = text.lower()

    for skill in skills:

        score = fuzz.token_set_ratio(
            skill.lower(),
            text
        )

        if score > 80:
            found_skills.append(skill)

    return found_skills

# =====================================================
# ANALYZE BUTTON
# =====================================================

analyze = st.button(
    "🚀 Analyze Digital Footprint"
)

if analyze:

    resume_text = ""

    if resume_file:

        temp_path = resume_file.name

        with open(
            temp_path,
            "wb"
        ) as f:

            f.write(
                resume_file.getbuffer()
            )

        resume_text = extract_text(
            temp_path
        )

    resume_skills = detect_skills(
        resume_text
    )

    linkedin_skills = detect_skills(
        linkedin_text
    )

    github_skills = detect_skills(
        github_text
    )
    # =====================================================
    # SCORE CALCULATION
    # =====================================================

    resume_score = min(
        len(resume_skills) * 5,
        100
    )

    linkedin_score = min(
        len(linkedin_skills) * 5,
        100
    )

    github_score = min(
        len(github_skills) * 5,
        100
    )

    employability_score = round(
        (
            resume_score * 0.40
            +
            linkedin_score * 0.30
            +
            github_score * 0.30
        ),
        2
    )

    # =====================================================
    # KPI DASHBOARD
    # =====================================================

    st.header("📊 Digital Footprint Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Resume Score",
        f"{resume_score}"
    )

    c2.metric(
        "LinkedIn Score",
        f"{linkedin_score}"
    )

    c3.metric(
        "GitHub Score",
        f"{github_score}"
    )

    c4.metric(
        "Employability Score",
        f"{employability_score}"
    )

    # =====================================================
    # ALL DETECTED SKILLS
    # =====================================================

    all_skills = list(
        set(
            resume_skills
            +
            linkedin_skills
            +
            github_skills
        )
    )

    st.subheader("🧠 Detected Skills")

    if len(all_skills) > 0:
        st.success(
            ", ".join(all_skills)
        )
    else:
        st.warning(
            "No skills detected."
        )

    # =====================================================
    # SKILL GAP ANALYSIS
    # =====================================================

    missing_skills = list(
        set(skills) - set(all_skills)
    )

    st.subheader("🎯 Missing Skills")

    if len(missing_skills) > 0:

        st.info(
            ", ".join(
                missing_skills[:10]
            )
        )

    else:

        st.success(
            "No major skill gaps found."
        )

    # =====================================================
    # AI PROFILE LEVEL
    # =====================================================

    st.subheader("🤖 AI Career Evaluation")

    if employability_score >= 80:

        st.success(
            "Excellent Profile. Internship and placement ready."
        )

    elif employability_score >= 60:

        st.warning(
            "Good Profile. Add more projects and skills."
        )

    elif employability_score >= 40:

        st.warning(
            "Average Profile. Improve LinkedIn and GitHub."
        )

    else:

        st.error(
            "Profile needs significant improvement."
        )

    # =====================================================
    # CAREER RECOMMENDATION ENGINE
    # =====================================================

    st.subheader("🚀 Recommended Career Path")

    skill_text = " ".join(
        all_skills
    ).lower()

    if (
        "power bi" in skill_text
        or "sql" in skill_text
        or "excel" in skill_text
    ):

        st.success(
            "Recommended Career: Data Analyst"
        )

    elif (
        "machine learning" in skill_text
        or "python" in skill_text
        or "data science" in skill_text
    ):

        st.success(
            "Recommended Career: Data Scientist"
        )

    elif (
        "html" in skill_text
        or "css" in skill_text
        or "javascript" in skill_text
        or "react" in skill_text
    ):

        st.success(
            "Recommended Career: Web Developer"
        )

    else:

        st.info(
            "Explore Software Development and AI domains."
        )
        
    import matplotlib.pyplot as plt
    import seaborn as sns
    
        # =====================================================
    # DATAFRAME REPORT
    # =====================================================

    report_df = pd.DataFrame({

        "Category": [
            "Resume",
            "LinkedIn",
            "GitHub"
        ],

        "Score": [
            resume_score,
            linkedin_score,
            github_score
        ]
    })

    st.subheader("📋 Detailed Report")

    st.dataframe(
        report_df,
        use_container_width=True
    )

    # =====================================================
    # SCORE DISTRIBUTION CHART
    # =====================================================

    st.subheader("📊 Score Distribution")

    fig, ax = plt.subplots(
        figsize=(8, 4)
    )

    ax.bar(
        report_df["Category"],
        report_df["Score"]
    )

    ax.set_ylabel(
        "Score"
    )

    ax.set_title(
        "Digital Profile Scores"
    )

    st.pyplot(fig)

    # =====================================================
    # PORTFOLIO STRENGTH PIE CHART
    # =====================================================

    st.subheader("🥧 Portfolio Strength")

    fig, ax = plt.subplots(
        figsize=(6, 6)
    )

    ax.pie(
        report_df["Score"],
        labels=report_df["Category"],
        autopct="%1.1f%%"
    )

    ax.set_title(
        "Profile Contribution"
    )

    st.pyplot(fig)

    # =====================================================
    # SKILL HEATMAP
    # =====================================================

    st.subheader("🔥 Skill Presence Heatmap")

    heatmap_data = pd.DataFrame({

        "Resume": [
            1 if s in resume_skills else 0
            for s in skills
        ],

        "LinkedIn": [
            1 if s in linkedin_skills else 0
            for s in skills
        ],

        "GitHub": [
            1 if s in github_skills else 0
            for s in skills
        ]

    }, index=skills)

    fig, ax = plt.subplots(
        figsize=(8, 8)
    )

    sns.heatmap(
        heatmap_data,
        cmap="YlGnBu",
        ax=ax
    )

    st.pyplot(fig)

    # =====================================================
    # TOP SKILLS SECTION
    # =====================================================

    st.subheader("🏆 Top Detected Skills")

    if len(all_skills) > 0:

        for skill in all_skills:

            st.success(
                f"✅ {skill}"
            )

    else:

        st.warning(
            "No skills detected."
        )

    # =====================================================
    # PROFILE READINESS
    # =====================================================

    st.subheader("🎯 Internship Readiness")

    if employability_score >= 85:

        st.success(
            "Excellent! Ready for internships and placements."
        )

    elif employability_score >= 70:

        st.success(
            "Good profile. Build 1-2 more projects."
        )

    elif employability_score >= 50:

        st.warning(
            "Improve GitHub portfolio and LinkedIn presence."
        )

    else:

        st.error(
            "Focus on skills, projects and profile building."
        )

    # =====================================================
    # CSV DOWNLOAD
    # =====================================================

    st.subheader("📥 Download Report")

    csv = report_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        label="Download CSV Report",

        data=csv,

        file_name="digital_footprint_report.csv",

        mime="text/csv"
    )

    # =====================================================
    # FINAL AI INSIGHT
    # =====================================================

    st.subheader("🧠 Final AI Insight")

    st.info(

        f"""
        Employability Score: {employability_score}

        Skills Detected: {len(all_skills)}

        Missing Skills: {len(missing_skills)}

        Recommended Focus:
        Improve portfolio quality,
        add real-world projects,
        and strengthen LinkedIn networking.
        """
    )