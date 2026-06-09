import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import random

def create_pdf(filename, text_lines):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    y = height - 50
    for line in text_lines:
        c.drawString(50, y, line)
        y -= 20
        if y < 50:
            c.showPage()
            y = height - 50
    c.save()

def generate_mock_data():
    resumes_dir = os.path.join(os.path.dirname(__file__), 'resumes')
    jd_dir = os.path.join(os.path.dirname(__file__), 'job_descriptions')
    
    os.makedirs(resumes_dir, exist_ok=True)
    os.makedirs(jd_dir, exist_ok=True)
    
    # 1. Generate Job Descriptions
    jd1 = [
        "Job Title: Data Scientist",
        "Company: Tech Innovations Inc.",
        "Role Description:",
        "We are looking for a Data Scientist to analyze large amounts of raw information to find patterns that will help improve our company.",
        "Requirements:",
        "- Proven experience as a Data Scientist or Data Analyst",
        "- Experience in data mining",
        "- Understanding of machine-learning and operations research",
        "- Knowledge of R, SQL and Python",
        "- Experience using business intelligence tools (e.g. Tableau)",
        "- Strong math skills (e.g. statistics, algebra)",
        "- Problem-solving aptitude",
        "- Excellent communication and presentation skills",
        "- BSc/BA in Computer Science, Engineering or relevant field"
    ]
    
    jd2 = [
        "Job Title: Senior Software Engineer",
        "Company: Cloud Solutions Ltd.",
        "Role Description:",
        "We are seeking a Senior Software Engineer to lead the development of our core backend systems.",
        "Requirements:",
        "- 5+ years of experience in software development",
        "- Strong proficiency in Java, Python, or Go",
        "- Experience with cloud platforms like AWS or Azure",
        "- Familiarity with containerization technologies like Docker and Kubernetes",
        "- Experience designing scalable microservices",
        "- Strong understanding of database design (SQL and NoSQL)",
        "- Excellent leadership and mentoring skills",
        "- Agile/Scrum experience"
    ]
    
    with open(os.path.join(jd_dir, 'jd_data_scientist.txt'), 'w') as f:
        f.write("\n".join(jd1))
        
    with open(os.path.join(jd_dir, 'jd_software_engineer.txt'), 'w') as f:
        f.write("\n".join(jd2))

    # 2. Generate Resumes
    # Data Science Resumes
    ds_skills = [
        "Python, Machine Learning, Data Analysis, SQL, TensorFlow, Keras, Deep Learning",
        "R, Python, Tableau, Statistics, Predictive Modeling, NLP, Scikit-learn",
        "Python, SQL, PyTorch, Computer Vision, Git, Communication",
        "Java, Python, Hadoop, Spark, Big Data, SQL, Machine Learning",
        "Data Mining, SQL, Excel, Python, PowerBI, Statistical Analysis"
    ]
    
    # Software Engineer Resumes
    se_skills = [
        "Java, Spring Boot, Microservices, AWS, Docker, Kubernetes, SQL",
        "Python, Django, React, PostgreSQL, Git, AWS, CI/CD",
        "Go, C++, Linux, Networking, Docker, Kubernetes, Distributed Systems",
        "JavaScript, Node.js, Express, MongoDB, React, AWS, Team Leadership",
        "Java, Python, SQL, C#, .NET, Azure, Agile Methodologies"
    ]
    
    # Mixed / Poor Fit Resumes
    mixed_skills = [
        "HTML, CSS, JavaScript, Photoshop, Graphic Design, Creativity",
        "Sales, Marketing, Communication, CRM, Excel, Microsoft Word",
        "Project Management, Agile, Scrum, Jira, Team Leadership, Risk Management",
        "Python, Flask, HTML, CSS, Basic SQL",
        "Accounting, Finance, Excel, QuickBooks, Auditing"
    ]
    
    all_skill_profiles = []
    for s in ds_skills: all_skill_profiles.append(("Data_Science", s))
    for s in se_skills: all_skill_profiles.append(("Software_Engineering", s))
    for s in mixed_skills: all_skill_profiles.append(("Other", s))
    
    # Generate 15 PDF resumes
    for i, (role, skills) in enumerate(all_skill_profiles):
        name = f"Candidate_{i+1:02d}_{role}"
        content = [
            f"Name: {name.replace('_', ' ')}",
            "Contact: candidate@example.com | 555-0100",
            "",
            "Professional Summary:",
            "Dedicated professional with a strong background in technology and a passion for learning new skills.",
            "Always looking for opportunities to grow and contribute to a successful team.",
            "",
            "Experience:",
            "- 3 years of experience in related field.",
            "- Delivered multiple projects on time and within budget.",
            "- Collaborated with cross-functional teams.",
            "",
            "Education:",
            "- Bachelor of Science",
            "",
            "Skills:"
        ]
        
        # Add skills
        skill_list = [s.strip() for s in skills.split(',')]
        for skill in skill_list:
            content.append(f"- {skill}")
            
        filename = os.path.join(resumes_dir, f"{name}.pdf")
        create_pdf(filename, content)

    print(f"Generated 15 Mock PDF Resumes in {resumes_dir}")
    print(f"Generated 2 Mock Job Descriptions in {jd_dir}")

if __name__ == "__main__":
    generate_mock_data()
