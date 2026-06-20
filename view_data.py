from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

students = db["students"]

for student in students.find().limit(10):

    print(student)tudent)