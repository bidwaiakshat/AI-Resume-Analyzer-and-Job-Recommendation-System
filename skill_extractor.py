import os,json
import pandas as pd
from dotenv import load_dotenv
from groq import Groq
from text_cleaner import clean_text

load_dotenv()

api_key = os.getenv("Groq_API_Key")

client = Groq(api_key = api_key) if api_key else None

skills_df = pd.read_csv("data/skill_dictionary.csv")
skill_list = skills_df["skill"].str.strip().str.lower().tolist()
skills_df["category"] = skills_df["category"].str.strip().str.lower()
skill_categ = dict(zip(skills_df["skill"], skills_df["category"]))

def keyword_skills(resume_text):
    return [s for s in skill_list if f" {s} " in f" {resume_text} "]

def groq_skills(resume_text):
    prompt = f"""You are a resume skill tagger.
From the ALLOWED SKILLS list, return only the skills this resume shows evidence of
(including implied skills, e.g. "built prediction models" implies "machine learning").
Do not return any skill that is not in the list. Ignore names, gender, age, religion,
nationality and any other personal information. Reply with only a JSON list of strings, for example ["python", "sql"], and nothing else.

ALLOWED SKILLS LIST: {", ".join(skill_list)}

RESUME:
{resume_text}"""
    response = client.chat.completions.create(model = "openai/gpt-oss-120b", messages = [{"role": "user", "content": prompt}])
    text = response.choices[0].message.content.replace("```json", "").replace("```", "").strip()
    skills = json.loads(text)
    return [s.lower() for s in skills if s.lower() in skill_list]

def extract_skills(resume_text, use_llm=False):
    resume_text = clean_text(resume_text)

    if use_llm and client:
        try:
            print("CALLING GROQ...")
            result = groq_skills(resume_text)
            print("GROQ WORKED:", result)
            return result
        except Exception as e:
            print("GROQ FAILED:", e)
    else:
        print("USING KEYWORD MATCHING (use_llm =", use_llm, ", client =", client is not None, ")")
    return keyword_skills(resume_text)

def group_skills(skills):
    grouped = {}
    for s in skills:
        grouped.setdefault(skill_categ[s], []).append(s)
    return grouped