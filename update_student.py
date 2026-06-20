from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

students = db["students"]

student_id = int(input("Enter Student ID: "))

new_cgpa = float(input("Enter New CGPA: "))

result = students.update_one(

    {"student_id": student_id},

    {

        "$set": {

            "cgpa": new_cgpa

        }

    }

)

if result.modified_count > 0:

    print("Student Updated Successfully!")

else:

    print("No Student Found")