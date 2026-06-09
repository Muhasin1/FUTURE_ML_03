import pandas as pd

def rank_candidates(scores_dict, resume_skills_dict, jd_skills):
    """
    Ranks candidates based on similarity scores and identifies skill gaps.
    
    scores_dict: dict mapping filename -> score
    resume_skills_dict: dict mapping filename -> list of extracted skills
    jd_skills: list of skills extracted from JD
    
    Returns a sorted Pandas DataFrame.
    """
    results = []
    jd_skills_set = set([s.lower() for s in jd_skills])
    
    for filename, score in scores_dict.items():
        r_skills = resume_skills_dict.get(filename, [])
        r_skills_set = set([s.lower() for s in r_skills])
        
        matched_skills = list(jd_skills_set.intersection(r_skills_set))
        missing_skills = list(jd_skills_set.difference(r_skills_set))
        
        # Capitalize for display
        matched_skills = [s.title() for s in matched_skills]
        missing_skills = [s.title() for s in missing_skills]
        
        results.append({
            'Candidate_File': filename,
            'Match_Percentage': score,
            'Extracted_Skills': ", ".join([s.title() for s in r_skills]),
            'Matched_JD_Skills': ", ".join(matched_skills),
            'Missing_JD_Skills': ", ".join(missing_skills)
        })
        
    df = pd.DataFrame(results)
    
    # Sort by match percentage descending
    if not df.empty:
        df = df.sort_values(by='Match_Percentage', ascending=False).reset_index(drop=True)
        
    return df
