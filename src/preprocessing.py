import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Ensure you have run:
# nltk.download('stopwords')
# nltk.download('wordnet')
# nltk.download('punkt')
# nltk.download('punkt_tab')

def clean_text(text):
    """
    Cleans raw text extracted from PDF.
    - Lowecases text
    - Removes punctuation
    - Removes numbers
    - Removes extra spaces
    - Lemmatizes tokens
    """
    if not isinstance(text, str):
        return ""
        
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Tokenization and Stopword Removal
    try:
        tokens = nltk.word_tokenize(text)
        stop_words = set(stopwords.words('english'))
        # Add custom stopwords common in resumes
        stop_words.update(['experience', 'education', 'skills', 'name', 'contact', 'summary', 'professional', 'related', 'field', 'years'])
        
        tokens = [word for word in tokens if word not in stop_words]
        
        # Lemmatization
        lemmatizer = WordNetLemmatizer()
        tokens = [lemmatizer.lemmatize(word) for word in tokens]
        
        return ' '.join(tokens)
    except LookupError:
        # Fallback if NLTK not downloaded yet
        return text
