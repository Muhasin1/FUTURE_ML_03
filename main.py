import os
import sys
import pandas as pd

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.pdf_reader import read_all_resumes, read_job_description
from src.preprocessing import clean_text
from src.skill_extractor import extract_skills, extract_skills_from_jd
from src.similarity import batch_similarity_scores
from src.ranking import rank_candidates

def run_pipeline(jd_filename):
    resumes_dir = os.path.join(os.path.dirname(__file__), 'data', 'resumes')
    jd_dir = os.path.join(os.path.dirname(__file__), 'data', 'job_descriptions')
    outputs_dir = os.path.join(os.path.dirname(__file__), 'outputs')
    os.makedirs(outputs_dir, exist_ok=True)
    
    jd_path = os.path.join(jd_dir, jd_filename)
    if not os.path.exists(jd_path):
        print(f"Error: JD file {jd_path} not found.")
        return
        
    print(f"--- Starting ATS Pipeline for {jd_filename} ---")
    
    # 1. Read JD
    jd_raw_text = read_job_description(jd_path)
    jd_clean = clean_text(jd_raw_text)
    jd_skills = extract_skills_from_jd(jd_raw_text)
    print(f"Target JD Skills: {', '.join(jd_skills)}")
    
    # 2. Read Resumes
    print(f"\nParsing resumes from {resumes_dir}...")
    resume_texts = read_all_resumes(resumes_dir)
    print(f"Successfully loaded {len(resume_texts)} resumes.")
    
    # 3. Clean and Extract Skills
    resume_clean_texts = {}
    resume_skills = {}
    
    for filename, text in resume_texts.items():
        resume_clean_texts[filename] = clean_text(text)
        resume_skills[filename] = extract_skills(text)
        
    # 4. Calculate Similarity
    print("\nCalculating similarity scores via TF-IDF & Cosine Similarity...")
    scores = batch_similarity_scores(resume_clean_texts, jd_clean)
    
    # 5. Rank Candidates
    print("\nRanking candidates and identifying skill gaps...")
    df_ranking = rank_candidates(scores, resume_skills, jd_skills)
    
    # Save output
    output_path = os.path.join(outputs_dir, f"ranking_{jd_filename.replace('.txt', '.csv')}")
    df_ranking.to_csv(output_path, index=False)
    
    print("\n--- TOP 3 CANDIDATES ---")
    display_df = df_ranking[['Candidate_File', 'Match_Percentage', 'Missing_JD_Skills']].head(3)
    print(display_df.to_string(index=False))
    
    print(f"\nFull ranking saved to {output_path}")

if __name__ == "__main__":
    # If the user ran data generation, these JDs exist
    print("Testing Pipeline with Data Scientist JD...")
    run_pipeline("jd_data_scientist.txt")
