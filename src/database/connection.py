# src/connection.py

import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables from .env file
load_dotenv()

# Get MongoDB URI from environment
mongo_uri = os.getenv("MONGO_URI")

# Create MongoDB client
client = MongoClient(mongo_uri)

# Select database
db = client["task_manager"]

# Optional: print confirmation
try:
    client.admin.command('ping')
    print("✅ MongoDB connected successfully!")

    # --------- TEST INSERT & READ ----------
    # Insert a test task
    db.tasks.insert_one({
        "title": "Python Test",
        "description": "Check connection",
        "status": "pending"
    })

    # Fetch all tasks and print
    print("📄 Current tasks in DB:")
    for task in db.tasks.find():
        print(task)

except Exception as e:
    print("❌ Connection failed:", e)
