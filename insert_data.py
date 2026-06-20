from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

students = db["students"]

data = {
    "name": "Kashif",
    "skills": ["HTML", "CSS", "JavaScript"],
    "education": "BSCS",
    "interest": "Web Development"
}

students.insert_one(data)

print("Data Inserted Successfully!")