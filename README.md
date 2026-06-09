# AI Resume Screening & Candidate Ranking System

![Project Banner](screenshots/top_candidates.png)

## 📌 Project Overview
The **AI Resume Screening & Candidate Ranking System** is a powerful Machine Learning and NLP application that automates the recruitment pipeline. It parses PDF resumes, extracts essential skills, compares them against Job Descriptions using **TF-IDF and Cosine Similarity**, and ranks candidates based on their role fit. It also identifies missing skills (skill gaps), helping recruiters make faster, data-driven hiring decisions.

---

## 🚀 Key Features
- **PDF Parsing:** Automatically extracts structured text from `.pdf` resume files.
- **NLP Skill Extraction:** Uses `spaCy` and `NLTK` to extract hard technical skills and soft skills from resumes and job descriptions.
- **Candidate Ranking:** Calculates Cosine Similarity scores using TF-IDF vectorization to rank applicants against the target job role.
- **Skill Gap Analysis:** Automatically identifies exactly which skills a candidate is missing compared to the job description.
- **Interactive Web App:** Includes a modern `Streamlit` dashboard to upload resumes, view rankings, and visualize skill matches in real time.

---

## 🛠️ Technologies Used
* **Python 3.10+**
* **NLP:** `spaCy`, `NLTK`, `Scikit-Learn` (TF-IDF Vectorizer)
* **Data Processing:** `Pandas`, `NumPy`
* **File Handling:** `PyPDF2`
* **Web App Frontend:** `Streamlit`, `Plotly`
* **Visualization:** `Matplotlib`, `Seaborn`
* **Jupyter Notebooks** for EDA and experimental modeling

---

## 📁 Project Structure

```bash
resume-screening-system/
│
├── app/
│   └── app.py                     # Streamlit frontend application
│
├── data/
│   ├── job_descriptions/          # Target job description txt files
│   └── resumes/                   # Candidate PDF resumes
│
├── models/                        # Pre-trained models or saved vectorizers
│
├── notebooks/                     # Jupyter notebooks for EDA and workflow
│   └── 01_Resume_Screening_Workflow.ipynb
│
├── outputs/                       # Final ranking CSV outputs
│   └── ranking_jd_data_scientist.csv
│
├── screenshots/                   # Generated visualizations
│   └── top_candidates.png
│
├── src/                           # Core ML & NLP modules
│   ├── pdf_reader.py              # PDF extraction utilities
│   ├── preprocessing.py           # Text cleaning and tokenization
│   ├── ranking.py                 # Candidate ranking and skill gap logic
│   ├── similarity.py              # TF-IDF and Cosine Similarity scoring
│   └── skill_extractor.py         # Keyword extraction using NLP
│
├── main.py                        # Main CLI pipeline script
└── requirements.txt               # Project dependencies
```

---

## ⚙️ Setup and Installation

**1. Clone the repository:**
```bash
git clone https://github.com/your-username/resume-screening-system.git
cd resume-screening-system
```

**2. Create a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

**4. Generate Mock Data (Optional):**
If you want to test the system without bringing your own resumes, run the script to generate 15 synthetic candidate PDFs and a Data Scientist job description:
```bash
python data/generate_mock_data.py
```

---

## 🧠 Usage

### Running the CLI Pipeline
You can run the entire extraction, similarity calculation, and ranking pipeline from the command line.
```bash
python main.py
```
This will output a CSV file in the `outputs/` directory containing the full candidate rankings.

### Running the Web Dashboard
Launch the interactive Streamlit dashboard:
```bash
streamlit run app/app.py
```
Navigate to `http://localhost:8501` to view your application!

---

## 📈 Next Steps & Future Enhancements
* Incorporate large language models (LLMs) to perform semantic understanding beyond keyword matching.
* Add support for parsing `.docx` files.
* Build a database backend to store candidate profiles securely.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📝 License
This project is open-source and available under the MIT License.
