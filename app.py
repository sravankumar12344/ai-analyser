from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader
import random

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

skills_list = [
    "python",
    "java",
    "html",
    "css",
    "javascript",
    "react",
    "sql",
    "azure",
    "aws",
    "flask",
    "django",
    "git",
    "github",
    "docker",
    "kubernetes",
    "linux",
    "api",
    "nodejs"
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():

    file = request.files['resume']

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)

    file.save(filepath)

    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    text = text.lower()

    found_skills = []
    missing_skills = []

    for skill in skills_list:

        if skill in text:
            found_skills.append(skill)

        else:
            missing_skills.append(skill)

    matched_skills = len(found_skills)

    # ATS SCORE CALCULATION

    ats_score = 35

    ats_score += matched_skills * 3

    if len(text) > 2000:
        ats_score += 10

    if "project" in text:
        ats_score += 5

    if "experience" in text:
        ats_score += 5

    if "internship" in text:
        ats_score += 5

    if "certification" in text:
        ats_score += 5

    if "github" in text:
        ats_score += 5

    # LIMIT SCORE

    if ats_score > 92:
        ats_score = random.randint(85, 92)

    if ats_score < 30:
        ats_score = random.randint(30, 45)

    # FEEDBACK

    if ats_score >= 85:
        feedback = "Excellent Resume"
    elif ats_score >= 70:
        feedback = "Strong Resume"
    elif ats_score >= 55:
        feedback = "Good but Needs Improvement"
    else:
        feedback = "Resume Needs Major Improvements"

    # STRENGTHS

    strengths = []

    if "python" in found_skills:
        strengths.append("Strong Python development skills")

    if "azure" in found_skills or "aws" in found_skills:
        strengths.append("Cloud technologies detected")

    if "react" in found_skills:
        strengths.append("Frontend development experience found")

    if "sql" in found_skills:
        strengths.append("Database knowledge present")

    if "github" in found_skills:
        strengths.append("Good project portfolio indicators")

    if "docker" in found_skills:
        strengths.append("DevOps and containerization exposure")

    # IMPROVEMENTS

    improvements = []

    if "docker" not in found_skills:
        improvements.append("Add Docker skills for deployment roles")

    if "kubernetes" not in found_skills:
        improvements.append("Learning Kubernetes can improve cloud profile")

    if "azure" not in found_skills:
        improvements.append("Add Azure cloud projects or certifications")

    if "github" not in found_skills:
        improvements.append("Mention GitHub or portfolio projects")

    if "internship" not in text:
        improvements.append("Add internship or practical experience")

    if "project" not in text:
        improvements.append("Include strong project descriptions")

    if len(text) < 1500:
        improvements.append("Resume content is too short")

    if not improvements:
        improvements.append("Resume is well optimized")

    return render_template(
        'index.html',
        skills=found_skills,
        missing_skills=missing_skills,
        score=ats_score,
        feedback=feedback,
        strengths=strengths,
        improvements=improvements
    )

if __name__ == '__main__':
    app.run(debug=True)
