import streamlit as st
import pandas as pd
import os
import sys
import tempfile
import plotly.express as px

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.pdf_reader import extract_text_from_pdf
from src.preprocessing import clean_text
from src.skill_extractor import extract_skills, extract_skills_from_jd
from src.similarity import calculate_similarity
from src.ranking import rank_candidates

st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

st.title("📄 AI-Powered Resume Screener & ATS")
st.markdown("""
Upload multiple resumes and a Job Description to automatically rank candidates based on 
**TF-IDF Cosine Similarity** and **Skill Gap Analysis**.
""")

# Sidebar inputs
st.sidebar.header("Job Description")
jd_text_input = st.sidebar.text_area("Paste Job Description Here:", height=300)

st.sidebar.header("Upload Resumes")
uploaded_files = st.sidebar.file_uploader("Upload PDF Resumes", type=["pdf"], accept_multiple_files=True)

if st.sidebar.button("Run Screening Pipeline", type="primary"):
    if not jd_text_input.strip():
        st.error("Please paste a Job Description.")
    elif not uploaded_files:
        st.error("Please upload at least one PDF Resume.")
    else:
        with st.spinner("Processing documents..."):
            # Process JD
            jd_clean = clean_text(jd_text_input)
            jd_skills = extract_skills_from_jd(jd_text_input)
            
            # Process Resumes
            resume_texts = {}
            for uploaded_file in uploaded_files:
                # Save temp file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    tmp_path = tmp.name
                
                text = extract_text_from_pdf(tmp_path)
                resume_texts[uploaded_file.name] = text
                os.unlink(tmp_path) # clean up
            
            # Clean and Extract Skills
            resume_clean_texts = {}
            resume_skills = {}
            scores = {}
            
            for filename, text in resume_texts.items():
                clean_t = clean_text(text)
                resume_clean_texts[filename] = clean_t
                resume_skills[filename] = extract_skills(text)
                scores[filename] = calculate_similarity(clean_t, jd_clean)
                
            # Rank
            df_ranking = rank_candidates(scores, resume_skills, jd_skills)
            
            st.success("Screening Complete!")
            
            # Layout
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("🏆 Candidate Ranking")
                
                # Highlight top candidate
                if not df_ranking.empty:
                    top_candidate = df_ranking.iloc[0]
                    st.info(f"**Top Match:** {top_candidate['Candidate_File']} ({top_candidate['Match_Percentage']}%)")
                
                # Display interactive dataframe
                st.dataframe(df_ranking.style.background_gradient(subset=['Match_Percentage'], cmap='Greens'), use_container_width=True)
            
            with col2:
                st.subheader("Target JD Skills")
                st.write(", ".join(jd_skills) if jd_skills else "No specific skills detected in JD.")
                
                if not df_ranking.empty:
                    st.subheader("Match Distribution")
                    fig = px.bar(df_ranking, x='Candidate_File', y='Match_Percentage', 
                                 title="Similarity Score per Candidate",
                                 labels={'Candidate_File':'Candidate', 'Match_Percentage':'Score (%)'})
                    st.plotly_chart(fig, use_container_width=True)
