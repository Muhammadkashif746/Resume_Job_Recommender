from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["resume_job_recommender"]

jobs = db["jobs"]

skill = input("Enter Skill: ").strip()

results = jobs.find({

    "required_skills": {

        "$regex": f"^{skill}$",

        "$options": "i"

    }

})

found = False

print("\nMatching Jobs:\n")

for job in results:

    found = True

    print(

        job["job_title"],

        "|",

        job["company"],

        "|",

        job["location"]

    )

if not found:

    print("No matching jobs found.")