import os
import json

from pathlib import Path
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)

# Connect to MongoDB Atlas
mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)

db = client["flask_assignment"]
collection = db["submissions"]


# TASK 1: Read JSON data from file and return it
@app.route("/api", methods=["GET"])
def get_api_data():
    try:
        with open(BASE_DIR / "data.json", "r") as file:
            data = json.load(file)

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# TASK 2: Display the submission form
@app.route("/", methods=["GET"])
def home():
    return render_template("form.html")


# TASK 2: Save submitted form data in MongoDB
@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    # Validate the submitted information
    if not name or not email or not message:
        return render_template(
            "form.html",
            error="Please fill in all the fields."
        ), 400

    try:
        # Insert data into MongoDB
        submission = {
            "name": name,
            "email": email,
            "message": message
        }

        collection.insert_one(submission)

        # Redirect only after successful insertion
        return redirect(url_for("success"))

    except Exception as e:
        print("MongoDB insertion error:", e)

        # Display error on the same page
        return render_template(
            "form.html",
            error="Unable to submit your data. Please try again."
        ), 500


# Success page
@app.route("/success", methods=["GET"])
def success():
    return render_template("success.html")

# TASK 3: Display To-Do form
@app.route("/todo", methods=["GET"])
def todo():
    return render_template("todo.html")

if __name__ == "__main__":
    app.run(debug=True)