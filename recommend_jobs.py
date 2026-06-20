from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

students = db["students"]

jobs = db["jobs"]

student = students.find_one({

    "cgpa": {"$exists": True},

    "experience_years": {"$exists": True}

})

student_skills = student["skills"]

student_cgpa = student["cgpa"]

student_experience = student["experience_years"]

recommended = []

for job in jobs.find():

    matched_skills = set(
        student_skills
    ) & set(
        job["required_skills"]
    )

    score = len(matched_skills)

    if student_cgpa >= job["minimum_cgpa"]:

        score += 2

    if student_experience >= job["experience_required"]:

        score += 2

    if score >= 3:

        recommended.append({

            "job": job["job_title"],

            "company": job["company"],

            "score": score,

            "skills": list(matched_skills)

        })

recommended.sort(

    key=lambda x: x["score"],

    reverse=True

)

print("\nStudent Selected:\n")

print(student)

print("\nTop Recommended Jobs:\n")

for rec in recommended[:10]:

    print(

        rec["job"],

        "|",

        rec["company"],

        "| Score:",

        rec["score"]

    )

    print(

        "Matched Skills:",

        rec["skills"]

    )

    print()