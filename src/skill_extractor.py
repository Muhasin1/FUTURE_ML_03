import re

# Comprehensive dictionary of technical and soft skills
SKILL_DB = [
    "python", "machine learning", "data analysis", "sql", "tensorflow", "keras", 
    "deep learning", "r", "tableau", "statistics", "predictive modeling", "nlp", 
    "scikit-learn", "pytorch", "computer vision", "git", "communication", "java", 
    "hadoop", "spark", "big data", "data mining", "excel", "powerbi", 
    "statistical analysis", "spring boot", "microservices", "aws", "docker", 
    "kubernetes", "django", "react", "postgresql", "ci/cd", "go", "c++", 
    "linux", "networking", "distributed systems", "javascript", "node.js", 
    "express", "mongodb", "team leadership", "c#", ".net", "azure", "agile", 
    "html", "css", "photoshop", "graphic design", "creativity", "sales", 
    "marketing", "crm", "microsoft word", "project management", "scrum", 
    "jira", "risk management", "flask", "accounting", "finance", "quickbooks", "auditing"
]

def extract_skills(text):
    """
    Extracts skills from text using a predefined skill dictionary.
    """
    if not isinstance(text, str):
        return []
        
    text_lower = text.lower()
    extracted_skills = []
    
    for skill in SKILL_DB:
        # Use regex for exact word boundary matching where possible, 
        # but simple 'in' works well for lowercased texts for multi-word skills
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            extracted_skills.append(skill.title())
            
    return list(set(extracted_skills))

def extract_skills_from_jd(text):
    """
    Wrapper to extract skills specifically for Job Descriptions.
    """
    return extract_skills(text)
