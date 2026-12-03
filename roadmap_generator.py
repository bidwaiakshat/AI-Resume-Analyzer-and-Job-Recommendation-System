import os
import time
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
api_key = os.getenv("Groq_API_Key")

client = Groq(api_key=api_key) if api_key else None


def simple_roadmap(missing_skills):
    # used only if Gemini keeps failing
    roadmap = []
    week = 1
    for skill in missing_skills:
        roadmap.append("Week " + str(week) + ": Learn the basics of " + skill)
        week = week + 1
    return roadmap


def ask_gemini(prompt):
    if client is None:
        return None
    # try up to 3 times, waiting a bit longer each time
    for attempt in range(3):
        try:
            response = client.chat.completions.create(model="openai/gpt-oss-120b", messages=[{"role": "user", "content": prompt}])
            return response.choices[0].message.content
        except Exception as e:
            print("Gemini attempt", attempt + 1, "failed:", e)
            time.sleep(2 * (attempt + 1))   # wait 2s, then 4s, then 6s
    return None


def generate_roadmap(missing_skills, target_role):
    if len(missing_skills) == 0:
        return ["You already have all the skills listed for this role."]

    prompt = f"""A student wants to become a {target_role}.
They are missing these skills: {", ".join(missing_skills)}.

Write a beginner-friendly learning roadmap, one line per week, in this format:
Week 1: topic - one short practice task
Week 2: topic - one short practice task

Rules: maximum 6 weeks, cover every missing skill, reply with the week lines only."""

    text = ask_gemini(prompt)

    if text:
        roadmap = []
        for line in text.split("\n"):
            line = line.replace("*", "").replace("#", "").strip()
            if "Week" in line:
                roadmap.append(line[line.find("Week"):])
        if len(roadmap) > 0:
            return roadmap

    return simple_roadmap(missing_skills)