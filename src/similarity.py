from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, jd_text):
    """
    Calculates the cosine similarity between a single resume and a job description
    using TF-IDF vectorization.
    """
    # Create the vectorizer
    vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
    
    # Fit and transform the texts
    try:
        tfidf_matrix = vectorizer.fit_transform([jd_text, resume_text])
        # Calculate cosine similarity between the two vectors
        similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return round(similarity_score * 100, 2)
    except ValueError:
        # Empty text fallback
        return 0.0

def batch_similarity_scores(resume_texts_dict, jd_text):
    """
    Calculates similarities for multiple resumes against a single JD.
    Returns a dictionary mapping filename -> similarity score (0-100)
    """
    scores = {}
    
    # Optional optimization: Fit TF-IDF on JD + ALL resumes at once
    # For now, iterating uses the above func for simplicity and isolated scoring
    for filename, text in resume_texts_dict.items():
        score = calculate_similarity(text, jd_text)
        scores[filename] = score
        
    return scores
