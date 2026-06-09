import os
import PyPDF2
import glob

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a single PDF file.
    """
    text = ""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return text

def read_all_resumes(directory_path):
    """
    Reads all PDF files in a directory and returns a dictionary
    mapping filename to extracted text.
    """
    resume_texts = {}
    pdf_files = glob.glob(os.path.join(directory_path, "*.pdf"))
    
    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        text = extract_text_from_pdf(pdf_path)
        resume_texts[filename] = text
        
    return resume_texts

def read_job_description(file_path):
    """
    Reads a job description text file.
    """
    text = ""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
    except Exception as e:
        print(f"Error reading JD {file_path}: {e}")
    return text
