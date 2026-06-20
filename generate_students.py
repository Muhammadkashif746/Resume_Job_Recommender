from pymongo import MongoClient
import random

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

students = db["students"]

names = [
    "Ali","Ahmed","Usman","Bilal","Kashif",
    "Hamza","Saad","Awais","Zain","Hassan",
    "Fatima","Ayesha","Iqra","Noor","Laiba"
]

skills_pool = [
    "HTML","CSS","JavaScript","React",
    "Python","MongoDB","SQL","Java",
    "C++","AWS","Git","NodeJS",
    "Machine Learning","Docker"
]

fields = [
    "BSCS","BSIT","Software Engineering",
    "Data Science","Cyber Security"
]

cities = [
    "Lahore","Karachi","Islamabad",
    "Bahawalpur","Multan","Faisalabad"
]

student_data = []

for i in range(150):

    student = {

        "student_id": i + 1,

        "name": random.choice(names) + str(i),

        "skills": random.sample(
            skills_pool,
            random.randint(3,7)
        ),

        "education": random.choice(fields),

        "cgpa": round(
            random.uniform(2.0,4.0),1
        ),

        "city": random.choice(cities),

        "experience_years": random.randint(0,4)
    }

    student_data.append(student)

students.insert_many(student_data)

print("150 Student Records Inserted!")