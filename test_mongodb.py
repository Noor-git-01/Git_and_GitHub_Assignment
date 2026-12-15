import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")

client = MongoClient(mongo_uri)

# Create database
db = client["flask_assignment"]

# Create collection
collection = db["submissions"]

print("Database:", db.name)
print("Collection:", collection.name)

client.close()