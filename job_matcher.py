import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load the roles
roles_df = pd.read_csv("data/job_roles.csv")

def skills_to_text(skills):
    # "machine learning" -> "machine_learning" so it counts as ONE word
    text = ""
    for skill in skills:
        text = text + skill.replace(" ", "_") + " "
    return text

def compute_match_scores(resume_skills):
    # one text per role, made from its required skills
    role_texts = []
    for skills in roles_df["required_skills"]:
        role_texts.append(skills_to_text(skills.split(";")))

    resume_text = skills_to_text(resume_skills)

    # TF-IDF + cosine similarity
    vectorizer = TfidfVectorizer(token_pattern=r"\S+")
    role_vectors = vectorizer.fit_transform(role_texts)
    resume_vector = vectorizer.transform([resume_text])
    scores = cosine_similarity(resume_vector, role_vectors)[0]

    # table of role + score (0-100), highest first
    result = pd.DataFrame({"role": roles_df["role"], "score": scores * 100})
    result["score"] = result["score"].round().astype(int)
    return result.sort_values("score", ascending=False).reset_index(drop=True)

def top_roles(scores, n=3):
    return scores.head(n)

def skill_gap(resume_skills, role):
    row = roles_df[roles_df["role"] == role]
    required = row["required_skills"].iloc[0].split(";")

    found = []
    missing = []
    for skill in required:
        if skill in resume_skills:
            found.append(skill)
        else:
            missing.append(skill)
    return found, missing