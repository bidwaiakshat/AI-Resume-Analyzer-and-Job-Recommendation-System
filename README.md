# AI-Resume-Analyzer-and-Job-Recommendation-System

A Streamlit app that checks how well a resume matches job roles. Upload a PDF or DOCX resume and the app finds your skills, scores them against each role, recommends the top 3 roles, shows missing skills and generates a learning roadmap. Live link: https://ai-resume-analyzer-and-job-recommendation-system-gbanvmvhyfpnc.streamlit.app/

Match scores are estimates for guidance only, not hiring decisions.

Features
Upload PDF or DOCX resume
Skill extraction using a skill dictionary (optional Gemini AI detection)
Match score for each job role (TF-IDF + cosine similarity)
Top 3 recommended roles
Skill gap for a target role
Learning roadmap
Downloadable analysis report

Project Files
.env                   Your GROQ API key
app.py                 Streamlit interface
resume_parser.py       PDF / DOCX text extraction
text_cleaner.py        Text cleaning
skill_extractor.py     Skill extraction
job_matcher.py         Role matching and skill gap
roadmap_generator.py   Learning roadmap
requirements.txt       Dependencies
data/job_roles.csv
data/skill_dictionary.csv

How to Run
Install the requirements:
pip install -r requirements.txt

Without a key the app still works using keyword matching and a simple roadmap.

Start the app:
streamlit run app.py
Tech Stack

Python, Streamlit, pypdf, python-docx, pandas, scikit-learn, Google Gemini (optional)

Limitations
Keyword matching can miss skill variants (for example sklearn)
Only skills in the dictionary are detected
Scanned PDFs and DOCX tables may not be read
