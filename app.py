import streamlit as st
from resume_parser import extract_text
from skill_extractor import extract_skills, group_skills
from job_matcher import compute_match_scores, top_roles, skill_gap, roles_df
from roadmap_generator import generate_roadmap

st.title("AI Resume Analyzer and Job Recommendation System")
st.caption("This tool gives guidance only. Match scores are estimates, not hiring decisions.")


@st.cache_data
def get_skills(text, use_llm):
    # cached, so Gemini is not called again every time you click something
    return extract_skills(text, use_llm)


# ---------- 1. Upload ----------
uploaded = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
use_llm = st.checkbox("Use AI skill detection (sends resume text to Google Gemini)")

if uploaded is None:
    st.info("Please upload a resume to begin.")
    st.stop()

if uploaded.size > 5 * 1024 * 1024:
    st.error("File too large. Maximum size is 5 MB.")
    st.stop()

st.write("Uploaded file:", uploaded.name)

# ---------- 2. Extract text ----------
try:
    raw = extract_text(uploaded)
except ValueError as e:
    st.error(str(e))
    st.stop()

# ---------- 3. Skills ----------
skills = get_skills(raw, use_llm)

if len(skills) == 0:
    st.warning("No skills from our skill list were found in this resume.")
    st.stop()

st.header("Skills found in your resume")
grouped = group_skills(skills)
for category in grouped:
    st.write("**" + category.title() + ":** " + ", ".join(grouped[category]))

# ---------- 4. Match scores ----------
st.header("Match score for each role")
scores = compute_match_scores(skills)
st.bar_chart(scores.set_index("role")["score"])

st.header("Top 3 recommended roles")
top = top_roles(scores)
for i in range(len(top)):
    st.write(str(i + 1) + ". " + top.iloc[i]["role"] + " - " + str(top.iloc[i]["score"]) + "%")

# ---------- 5. Skill gap ----------
st.header("Skill gap for your target role")
target = st.selectbox("Choose a target role", roles_df["role"])
found, missing = skill_gap(skills, target)

st.write("**Skills you have:** " + (", ".join(found) if found else "none"))
st.write("**Missing skills:** " + (", ".join(missing) if missing else "none"))

# ---------- 6. Roadmap ----------
st.header("Learning roadmap")
if st.button("Generate learning roadmap"):
    st.session_state["roadmap"] = generate_roadmap(missing, target)
    st.session_state["roadmap_role"] = target

roadmap = []
if st.session_state.get("roadmap_role") == target:
    roadmap = st.session_state["roadmap"]

for line in roadmap:
    st.write(line)

# ---------- 7. Download report ----------
report = "AI RESUME ANALYSIS REPORT\n"
report += "File: " + uploaded.name + "\n\n"
report += "Skills found: " + ", ".join(skills) + "\n\n"
report += "Top 3 roles:\n"
for i in range(len(top)):
    report += str(i + 1) + ". " + top.iloc[i]["role"] + " - " + str(top.iloc[i]["score"]) + "%\n"
report += "\nTarget role: " + target + "\n"
report += "Missing skills: " + ", ".join(missing) + "\n"
if len(roadmap) > 0:
    report += "\nRoadmap:\n" + "\n".join(roadmap) + "\n"
report += "\nNote: scores are estimates, not hiring decisions.\n"

st.download_button("Download analysis report", report, file_name="resume_analysis.txt")