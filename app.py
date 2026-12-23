import streamlit as st
import fitz
from docx import Document
import pandas as pd

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER

from analyzer import (
    detect_sections,
    extract_skills,
    calculate_completeness,
    calculate_resume_score,
    calculate_ats_score,
    ats_detailed_analysis,
    generate_improvement_suggestions,
    extract_job_skills,
    match_skills,
    calculate_job_match,
    calculate_text_similarity,
    extract_job_keywords,
    match_job_keywords,
    calculate_keyword_match,
    calculate_final_job_match,
    generate_job_recommendations,
    recommend_job_roles
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("📄 AI Resume Analyzer & Job Matcher")

st.write(
    "Upload your resume in PDF or DOCX format to analyze "
    "your resume and match it with a job description."
)


# =========================================================
# RESUME UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)


# =========================================================
# PDF TEXT EXTRACTION
# =========================================================

def extract_pdf_text(uploaded_file):

    pdf_document = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    resume_text = ""

    for page in pdf_document:

        resume_text += page.get_text()

    pdf_document.close()

    return resume_text


# =========================================================
# DOCX TEXT EXTRACTION
# =========================================================

def extract_docx_text(uploaded_file):

    document = Document(uploaded_file)

    resume_text = ""

    # Extract normal paragraphs
    for paragraph in document.paragraphs:

        if paragraph.text.strip():

            resume_text += paragraph.text + "\n"


    # Extract tables
    for table in document.tables:

        for row in table.rows:

            row_text = []

            for cell in row.cells:

                if cell.text.strip():

                    row_text.append(
                        cell.text.strip()
                    )

            if row_text:

                resume_text += (
                    " | ".join(row_text)
                    + "\n"
                )


    return resume_text

# =========================================================
# PDF REPORT GENERATOR
# =========================================================

def create_pdf_report(
    file_name,
    resume_score,
    ats_score,
    completeness,
    skills,
    role_results,
    matched_skills=None,
    missing_skills=None
):

    pdf_file = "AI_Resume_Analysis_Report.pdf"

    document = SimpleDocTemplate(
        pdf_file,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    heading_style = styles["Heading2"]
    normal_style = styles["BodyText"]

    content = []


    # =====================================================
    # TITLE
    # =====================================================

    content.append(
        Paragraph(
            "AI Resume Analysis Report",
            title_style
        )
    )

    content.append(
        Spacer(1, 15)
    )


    content.append(
        Paragraph(
            f"<b>Resume:</b> {file_name}",
            normal_style
        )
    )

    content.append(
        Spacer(1, 15)
    )


    # =====================================================
    # SCORE SUMMARY
    # =====================================================

    content.append(
        Paragraph(
            "Resume Score Summary",
            heading_style
        )
    )

    score_data = [
        ["Score", "Result"],
        ["Resume Score", f"{resume_score}/100"],
        ["ATS Score", f"{ats_score}%"],
        ["Completeness", f"{completeness}%"]
    ]

    score_table = Table(
        score_data,
        colWidths=[250, 150]
    )

    score_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 8)
        ])
    )

    content.append(
        score_table
    )

    content.append(
        Spacer(1, 20)
    )


    # =====================================================
    # TECHNICAL SKILLS
    # =====================================================

    content.append(
        Paragraph(
            "Technical Skills",
            heading_style
        )
    )

    for category, skill_list in skills.items():

        if skill_list:

            content.append(
                Paragraph(
                    f"<b>{category}</b>: "
                    f"{', '.join(skill_list)}",
                    normal_style
                )
            )

            content.append(
                Spacer(1, 5)
            )


    content.append(
        Spacer(1, 15)
    )


    # =====================================================
    # RECOMMENDED JOB ROLES
    # =====================================================

    content.append(
        Paragraph(
            "Recommended Job Roles",
            heading_style
        )
    )

    role_data = [
        ["Job Role", "Match"]
    ]

    for result in role_results:

        role_data.append([
            result["role"],
            f"{result['score']}%"
        ])


    role_table = Table(
        role_data,
        colWidths=[300, 100]
    )

    role_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("ALIGN", (1, 0), (1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 8)
        ])
    )

    content.append(
        role_table
    )

    content.append(
        Spacer(1, 20)
    )


    # =====================================================
    # JOB MATCHING
    # =====================================================

    if matched_skills is not None:

        content.append(
            Paragraph(
                "Job Matching Results",
                heading_style
            )
        )


        if matched_skills:

            content.append(
                Paragraph(
                    "<b>Matched Skills:</b> "
                    + ", ".join(matched_skills),
                    normal_style
                )
            )

        else:

            content.append(
                Paragraph(
                    "<b>Matched Skills:</b> None",
                    normal_style
                )
            )


        content.append(
            Spacer(1, 8)
        )


        if missing_skills:

            content.append(
                Paragraph(
                    "<b>Missing Skills:</b> "
                    + ", ".join(missing_skills),
                    normal_style
                )
            )

        else:

            content.append(
                Paragraph(
                    "<b>Missing Skills:</b> None",
                    normal_style
                )
            )


    # =====================================================
    # BUILD PDF
    # =====================================================

    document.build(
        content
    )

    return pdf_file

# =========================================================
# PROCESS RESUME
# =========================================================

if uploaded_file is not None:

    file_name = uploaded_file.name

    file_extension = (
        file_name.split(".")[-1].lower()
    )


    try:

        # =================================================
        # EXTRACT RESUME TEXT
        # =================================================

        if file_extension == "pdf":

            resume_text = extract_pdf_text(
                uploaded_file
            )

        elif file_extension == "docx":

            resume_text = extract_docx_text(
                uploaded_file
            )

        else:

            st.error(
                "Unsupported file format."
            )

            st.stop()


        # =================================================
        # CHECK RESUME TEXT
        # =================================================

        if not resume_text.strip():

            st.error(
                "No readable text was found in the resume."
            )

            st.stop()


        st.success(
            f"Resume uploaded successfully: {file_name}"
        )


        # =================================================
        # STEP 3
        # EXTRACTED RESUME TEXT
        # =================================================

        with st.expander(
            "📄 View Extracted Resume Text"
        ):

            st.text_area(
                "Resume Content",
                resume_text,
                height=400,
                key="resume_content"
            )


        # =================================================
        # STEP 2
        # RESUME ANALYSIS TABS
        # =================================================

        st.subheader(
            "📑 Resume Analysis"
        )


        # -------------------------------------------------
        # Calculate Sections and Skills
        # -------------------------------------------------

        sections = detect_sections(
            resume_text
        )

        skills = extract_skills(
            resume_text
        )


        # -------------------------------------------------
        # Create Tabs
        # -------------------------------------------------

        tab1, tab2 = st.tabs(
            [
                "📑 Sections",
                "🛠 Technical Skills"
            ]
        )


        # -------------------------------------------------
        # TAB 1 - SECTION ANALYSIS
        # -------------------------------------------------

        with tab1:

            st.write(
                "### 📑 Resume Section Analysis"
            )

            for section, found in sections.items():

                if found:

                    st.success(
                        f"✓ {section}"
                    )

                else:

                    st.warning(
                        f"✗ {section}"
                    )


        # -------------------------------------------------
        # TAB 2 - TECHNICAL SKILLS
        # -------------------------------------------------

        with tab2:

            st.write(
                "### 🛠 Technical Skills Analysis"
            )

            for category, skill_list in skills.items():

                st.write(
                    f"### {category}"
                )

                if skill_list:

                    for skill in skill_list:

                        st.success(
                            f"✓ {skill}"
                        )

                else:

                    st.info(
                        "No skills detected"
                    )


        # =================================================
        # STEP 1
        # RESUME SCORE DASHBOARD
        # =================================================

        completeness = calculate_completeness(
            sections
        )

        resume_score = calculate_resume_score(
            sections,
            skills,
            resume_text
        )

        ats_score = calculate_ats_score(
            sections,
            skills,
            resume_text
        )


        st.subheader(
            "📊 Resume Overview"
        )


        col1, col2, col3 = st.columns(3)


        # -------------------------------------------------
        # Resume Score
        # -------------------------------------------------

        with col1:

            st.metric(
                "⭐ Resume Score",
                f"{resume_score}/100"
            )

            st.progress(
                resume_score / 100
            )


        # -------------------------------------------------
        # ATS Score
        # -------------------------------------------------

        with col2:

            st.metric(
                "🤖 ATS Score",
                f"{ats_score}%"
            )

            st.progress(
                ats_score / 100
            )


        # -------------------------------------------------
        # Completeness
        # -------------------------------------------------

        with col3:

            st.metric(
                "📊 Completeness",
                f"{completeness}%"
            )

            st.progress(
                completeness / 100
            )

        # =================================================
        # RESUME SCORE CHART
        # =================================================

        st.write("### 📊 Score Comparison")

        score_data = pd.DataFrame({
            "Score": [
                resume_score,
                ats_score,
                completeness
            ]
        }, index=[
            "Resume Score",
            "ATS Score",
            "Completeness"
        ])

        st.bar_chart(
            score_data
        )

        # =================================================
        # STEP 4
        # DETAILED ATS ANALYSIS
        # =================================================

        st.subheader(
            "🔍 Detailed ATS Analysis"
        )


        ats_analysis = ats_detailed_analysis(
            sections,
            skills,
            resume_text
        )


        # -------------------------------------------------
        # ATS TABS
        # -------------------------------------------------

        ats_tab1, ats_tab2, ats_tab3, ats_tab4 = st.tabs(
            [
                "📞 Contact",
                "📑 Structure",
                "🔑 Keywords",
                "📏 Resume Length"
            ]
        )


        # =================================================
        # ATS TAB 1 - CONTACT
        # =================================================

        with ats_tab1:

            st.write(
                "### 📞 Contact Information"
            )

            contact_data = ats_analysis[
                "contact"
            ]


            for item, found in contact_data.items():

                if found:

                    st.success(
                        f"✓ {item} detected"
                    )

                else:

                    st.warning(
                        f"✗ {item} not detected"
                    )


        # =================================================
        # ATS TAB 2 - STRUCTURE
        # =================================================

        with ats_tab2:

            st.write(
                "### 📑 Resume Structure"
            )

            section_data = ats_analysis[
                "sections"
            ]


            for section, found in section_data.items():

                if found:

                    st.success(
                        f"✓ {section}"
                    )

                else:

                    st.warning(
                        f"✗ {section}"
                    )


        # =================================================
        # ATS TAB 3 - KEYWORDS
        # =================================================

        with ats_tab3:

            st.write(
                "### 🔑 ATS Keywords"
            )


            detected_keywords = (
                ats_analysis[
                    "keywords"
                ]["detected"]
            )


            ats_missing_keywords = (
                ats_analysis[
                    "keywords"
                ]["missing"]
            )


            if detected_keywords:

                st.write(
                    "#### ✅ Detected Keywords"
                )


                for keyword in detected_keywords:

                    st.success(
                        f"✓ {keyword.title()}"
                    )


            else:

                st.info(
                    "No ATS keywords detected."
                )


            if ats_missing_keywords:

                st.write(
                    "#### ⚠ Suggested Action Keywords"
                )


                for keyword in ats_missing_keywords:

                    st.warning(
                        f"⚠ {keyword.title()}"
                    )


        # =================================================
        # ATS TAB 4 - RESUME LENGTH
        # =================================================

        with ats_tab4:

            st.write(
                "### 📏 Resume Length"
            )


            word_count = (
                ats_analysis[
                    "length"
                ]["word_count"]
            )


            length_status = (
                ats_analysis[
                    "length"
                ]["status"]
            )


            st.metric(
                "Word Count",
                word_count
            )


            if length_status == "Good":

                st.success(
                    "✓ Resume length is within "
                    "a reasonable range."
                )


            elif length_status == "Too Short":

                st.warning(
                    "⚠ Resume appears too short."
                )


            else:

                st.warning(
                    "⚠ Resume appears lengthy."
                )


        # =================================================
        # IMPROVEMENT SUGGESTIONS
        # =================================================

        st.subheader(
            "💡 Resume Improvement Suggestions"
        )


        suggestions = (
            generate_improvement_suggestions(
                sections,
                skills,
                resume_text
            )
        )


        for suggestion in suggestions:

            st.info(
                f"💡 {suggestion}"
            )


        # =================================================
        # JOB ROLE RECOMMENDATION
        # =================================================

        st.subheader(
            "💼 Recommended Job Roles"
        )


        role_results = recommend_job_roles(
            skills
        )


        top_roles = role_results[:5]


        # =================================================
        # TOP 3 JOB ROLES
        # =================================================

        col1, col2, col3 = st.columns(3)


        for index, result in enumerate(top_roles):

            role = result["role"]

            score = result["score"]


            if index == 0:

                with col1:

                    st.metric(
                        "🥇 Best Match",
                        role,
                        f"{score}%"
                    )

                    st.progress(
                        score / 100
                    )


            elif index == 1:

                with col2:

                    st.metric(
                        "🥈 Second Match",
                        role,
                        f"{score}%"
                    )

                    st.progress(
                        score / 100
                    )


            elif index == 2:

                with col3:

                    st.metric(
                        "🥉 Third Match",
                        role,
                        f"{score}%"
                    )

                    st.progress(
                        score / 100
                    )


        # =================================================
        # ALL JOB ROLE MATCHES
        # =================================================

        st.write(
            "### 📊 All Role Matches"
        )


        for result in role_results:

            role = result["role"]

            score = result["score"]


            st.write(
                f"**{role} — {score}%**"
            )


            st.progress(
                score / 100
            )

        # =========================================================
        # PDF REPORT
        # =========================================================

        st.subheader(
            "📄 Resume Analysis Report"
        )

        if st.button(
                "📄 Generate PDF Report",
                key="generate_pdf_button"
        ):
            pdf_file = create_pdf_report(
                file_name,
                resume_score,
                ats_score,
                completeness,
                skills,
                role_results
            )

            with open(
                    pdf_file,
                    "rb"
            ) as pdf:
                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf,
                    file_name="AI_Resume_Analysis_Report.pdf",
                    mime="application/pdf",
                    key="download_pdf_button"
                )

        # =========================================================
        # JOB ROLE CHART
        # =========================================================

        st.write(
            "### 📈 Job Role Match Chart"
        )

        role_chart_data = pd.DataFrame(
            {
                "Match": [
                    result["score"]
                    for result in role_results
                ]
            },
            index=[
                result["role"]
                for result in role_results
            ]
        )

        st.bar_chart(
            role_chart_data
        )


        # =================================================
        # JOB DESCRIPTION
        # =================================================

        st.subheader(
            "💼 Job Description"
        )


        job_description = st.text_area(
            "Paste the Job Description here:",
            height=250,
            placeholder=(
                "Example: We are looking for a "
                "Python Developer with knowledge "
                "of SQL, Django, REST API and Git..."
            ),
            key="job_description"
        )


        # =================================================
        # ANALYZE JOB DESCRIPTION
        # =================================================

        if st.button(
            "🔍 Analyze Job Description",
            key="analyze_job_button"
        ):

            if job_description.strip():

                st.success(
                    "Job Description received successfully!"
                )


                # =========================================
                # EXTRACT JOB SKILLS
                # =========================================

                job_skills = extract_job_skills(
                    job_description
                )


                st.subheader(
                    "🎯 Job Requirements"
                )


                for category, skill_list in job_skills.items():

                    st.write(
                        f"### {category}"
                    )


                    if skill_list:

                        for skill in skill_list:

                            st.success(
                                f"✓ {skill}"
                            )

                    else:

                        st.info(
                            "No skills detected"
                        )


                # =========================================
                # SKILL MATCHING
                # =========================================

                matched_skills, missing_skills = (
                    match_skills(
                        skills,
                        job_skills
                    )
                )


                # =========================================
                # SKILL MATCH SCORE
                # =========================================

                skill_match = calculate_job_match(
                    matched_skills,
                    job_skills
                )


                # =========================================
                # NLP TEXT SIMILARITY
                # =========================================

                text_similarity = (
                    calculate_text_similarity(
                        resume_text,
                        job_description
                    )
                )


                # =========================================
                # JOB KEYWORD EXTRACTION
                # =========================================

                job_keywords = (
                    extract_job_keywords(
                        job_description
                    )
                )


                # =========================================
                # MATCH JOB KEYWORDS
                # =========================================

                matched_keywords, missing_keywords = (
                    match_job_keywords(
                        resume_text,
                        job_keywords
                    )
                )


                # =========================================
                # KEYWORD MATCH SCORE
                # =========================================

                keyword_match = (
                    calculate_keyword_match(
                        matched_keywords,
                        job_keywords
                    )
                )


                # =========================================
                # FINAL JOB MATCH SCORE
                # =========================================

                final_job_match = (
                    calculate_final_job_match(
                        skill_match,
                        keyword_match,
                        text_similarity
                    )
                )


                # =========================================
                # FINAL JOB MATCH
                # =========================================

                st.subheader(
                    "🎯 Final Job Match Score"
                )


                st.metric(
                    "Overall Job Match",
                    f"{final_job_match}%"
                )


                st.progress(
                    final_job_match / 100
                )


                # =========================================
                # SCORE BREAKDOWN
                # =========================================

                st.write(
                    "### 📊 Match Score Breakdown"
                )


                col1, col2, col3 = st.columns(3)


                with col1:

                    st.metric(
                        "🛠 Skill Match",
                        f"{skill_match}%"
                    )


                with col2:

                    st.metric(
                        "🔑 Keyword Match",
                        f"{keyword_match}%"
                    )


                with col3:

                    st.metric(
                        "🧠 NLP Similarity",
                        f"{text_similarity}%"
                    )


                # =========================================
                # MATCHED SKILLS
                # =========================================

                st.subheader(
                    "🔍 Resume vs Job Matching"
                )


                st.write(
                    "### ✅ Matched Skills"
                )


                if matched_skills:

                    for skill in matched_skills:

                        st.success(
                            f"✓ {skill.title()}"
                        )

                else:

                    st.info(
                        "No matching skills found."
                    )


                # =========================================
                # MISSING SKILLS
                # =========================================

                st.write(
                    "### ❌ Missing Skills"
                )


                if missing_skills:

                    for skill in missing_skills:

                        st.error(
                            f"✗ {skill.title()}"
                        )

                else:

                    st.success(
                        "🎉 Your resume contains all "
                        "detected job skills!"
                    )


                # =========================================
                # JOB KEYWORDS
                # =========================================

                st.subheader(
                    "🔑 Job-Specific Keywords"
                )


                if matched_keywords:

                    st.write(
                        "### ✅ Matched Keywords"
                    )


                    for keyword in matched_keywords:

                        st.success(
                            f"✓ {keyword.title()}"
                        )


                if missing_keywords:

                    st.write(
                        "### ❌ Missing Keywords"
                    )


                    for keyword in missing_keywords:

                        st.warning(
                            f"⚠ {keyword.title()}"
                        )


                # =========================================
                # JOB-SPECIFIC RECOMMENDATIONS
                # =========================================

                st.subheader(
                    "💡 Job-Specific Recommendations"
                )


                job_recommendations = (
                    generate_job_recommendations(
                        matched_skills,
                        missing_skills,
                        matched_keywords,
                        missing_keywords
                    )
                )


                for recommendation in job_recommendations:

                    st.info(
                        f"💡 {recommendation}"
                    )


            else:

                st.warning(
                    "Please enter a Job Description."
                )


    except Exception as e:

        st.error(
            f"Error while processing resume: {e}"
        )
