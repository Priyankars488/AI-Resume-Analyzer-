from flask import Flask, request, jsonify
from flask_cors import CORS
import fitz

app = Flask(__name__)
CORS(app)

skills_list = [
    "python", "java", "c", "c++", "html",
    "css", "javascript", "react", "sql",
    "mysql", "mongodb", "flask", "machine learning",
    "data structures", "git", "communication"
]

@app.route("/")
def home():
    return "ResumeIQ Backend is Running!"

@app.route("/analyze", methods=["POST"])
def analyze_resume():

    if "resume" not in request.files:
        return jsonify({"error": "Please upload a resume"}), 400

    file = request.files["resume"]

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "PDF files only"}), 400

    try:
        pdf = fitz.open(stream=file.read(), filetype="pdf")

        resume_text = ""

        for page in pdf:
            resume_text += page.get_text()

        pdf.close()

        if not resume_text.strip():
            return jsonify({"error": "No readable text found"}), 400

        text = resume_text.lower()

        found_skills = [
            skill for skill in skills_list
            if skill in text
        ]

        missing_skills = [
            skill for skill in skills_list
            if skill not in text
        ]

        ats_score = round(
            (len(found_skills) / len(skills_list)) * 100
        )

        return jsonify({
            "message": "Resume analysis completed!",
            "ats_score": ats_score,
            "skills_found": found_skills,
            "missing_skills": missing_skills,
            "total_skills": len(found_skills)
        })

    except Exception:
        return jsonify({"error": "Unable to analyze PDF"}), 400

@app.route("/match-job", methods=["POST"])
def match_job():

    if "resume" not in request.files:
        return jsonify({"error": "Please upload your resume"}), 400

    job_description = request.form.get("job_description", "")

    if not job_description.strip():
        return jsonify({"error": "Please enter job description"}), 400

    try:
        file = request.files["resume"]

        pdf = fitz.open(
            stream=file.read(),
            filetype="pdf"
        )

        resume_text = ""

        for page in pdf:
            resume_text += page.get_text()

        pdf.close()

        if not resume_text.strip():
            return jsonify({"error": "No readable text found"}), 400

        resume_text = resume_text.lower()
        job_text = job_description.lower()

        matching_skills = [
            skill for skill in skills_list
            if skill in resume_text and skill in job_text
        ]

        required_skills = [
            skill for skill in skills_list
            if skill in job_text
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in resume_text
        ]

        if required_skills:
            match_score = round(
                len(matching_skills) / len(required_skills) * 100
            )
        else:
            match_score = 0

        return jsonify({
            "match_score": match_score,
            "matching_skills": matching_skills,
            "missing_skills": missing_skills
        })

    except Exception:
        return jsonify({"error": "Unable to match resume"}), 400
if __name__ == "__main__":
    app.run(debug=True, port=5000)