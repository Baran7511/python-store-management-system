
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

try:
    client.admin.command("ping")
    print("MongoDB connection successful!")

    db = client["store_db"]
    comments = db["comments"]

    print("Database:", db.name)
    print("Collection:", comments.name)

except Exception as e:
    print("Connection error:", e)

finally:
    client.close()