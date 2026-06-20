from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

students = db["students"]

student_id = int(input("Enter Student ID to Delete: "))

result = students.delete_one(

    {

        "student_id": student_id

    }

)

if result.deleted_count > 0:

    print("Student Deleted Successfully!")

else:

    print("Student Not Found")