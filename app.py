from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from PyPDF2 import PdfReader
import os
import spacy

app = Flask(__name__)
nlp = spacy.load("en_core_web_sm")

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["resume_job_recommender"]

jobs_collection = db["jobs"]
students_collection = db["students"]

# Upload Folder
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# HOME PAGE
@app.route('/')
def home():
    return render_template("index.html")


# SEARCH PAGE
@app.route('/search', methods=['GET', 'POST'])
def search():

    results = []

    if request.method == 'POST':

        skill = request.form['skill']

        results = jobs_collection.find({

            "required_skills": {

                "$regex": skill,

                "$options": "i"

            }

        }).limit(10)

    return render_template(
        "search.html",
        jobs=results
    )


# RECOMMENDATION BY STUDENT ID
@app.route('/recommend/<int:student_id>')
def recommend(student_id):

    student = students_collection.find_one({

        "student_id": student_id

    })

    if not student:
        return "Student Not Found"

    recommendations = []

    for job in jobs_collection.find():

        student_skills = [
            skill.lower()
            for skill in student["skills"]
        ]

        job_skills = [
            skill.lower()
            for skill in job["required_skills"]
        ]

        matched_skills = set(student_skills) & set(job_skills)

        if len(job_skills) > 0:
            score = int(
                (len(matched_skills) / len(job_skills)) * 100
            )
        else:
            score = 0

        if student["cgpa"] >= job.get(
                "minimum_cgpa", 0):

            score += 10

        if score > 0:

            recommendations.append({

                "job_title": job["job_title"],

                "company": job["company"],

                "score": score,

                "matched_skills": list(matched_skills),

                "location": job["location"],

                "salary": job["salary"],

                "employment_type": job["employment_type"]

            })

    recommendations = sorted(
        recommendations,
        key=lambda x: x["score"],
        reverse=True
    )

    return render_template(

        "recommend.html",

        student=student,

        recommendations=recommendations[:10]

    )


# STUDENT PAGE
@app.route('/student', methods=['GET', 'POST'])
def student():

    if request.method == 'POST':

        student_id = int(
            request.form['student_id']
        )

        return redirect(
            f"/recommend/{student_id}"
        )

    return render_template(
        "student_form.html"
    )


# RESUME UPLOAD
@app.route('/upload', methods=['GET', 'POST'])
def upload_resume():

    if request.method == 'POST':

        file = request.files['resume']

        filepath = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(filepath)

        # Extract text from PDF
        reader = PdfReader(filepath)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        # Skills List
        skills_list = [

            "python",
            "java",
            "html",
            "css",
            "javascript",
            "react",
            "nodejs",
            "sql",
            "mongodb",
            "flask",
            "django",
            "aws",
            "docker",
            "git",
            "github",
            "c++",
            "php",
            "bootstrap",
            "tailwind",
            "mysql"

        ]

        extracted_skills = []

        for skill in skills_list:

            if skill.lower() in text.lower():

                extracted_skills.append(
                    skill
                )

        recommendations = []

        resume_skills = [

            skill.lower()

            for skill in extracted_skills

        ]

        for job in jobs_collection.find():

            job_skills = [

                skill.lower()

                for skill in job.get(
                    "required_skills", []
                )

            ]

            matched = set(
                resume_skills
            ) & set(
                job_skills
            )

            if len(job_skills) > 0:

                score = int(
                    (len(matched) / len(job_skills)) * 100
                )

            else:

                score = 0

            if score > 0:

                recommendations.append({

                    "job_title":
                    job["job_title"],

                    "company":
                    job["company"],

                    "score":
                    score,

                    "matched_skills":
                    list(matched),

                    "location":
                    job["location"],

                    "salary":
                    job["salary"],

                    "employment_type":
                    job["employment_type"]

                })

        recommendations = sorted(

            recommendations,

            key=lambda x: x["score"],

            reverse=True

        )

        return render_template(

            "recommend.html",

            student={

                "name":
                "Resume User",

                "skills":
                extracted_skills

            },

            recommendations=recommendations[:10]

        )

    return render_template(
        "upload_resume.html"
    )


# RUN SERVER
if __name__ == "__main__":

    app.run(
        debug=True
    )