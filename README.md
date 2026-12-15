# Flask and MongoDB Atlas Assignment

## 1. Project Overview

This project demonstrates a Flask web application integrated with MongoDB Atlas.

It contains two main tasks:

- Task 1: A Flask API that reads JSON data from a backend file and returns it as a JSON response.
- Task 2: An HTML form that collects user information and stores it in MongoDB Atlas.

## 2. Technologies Used

- Python
- Flask
- MongoDB Atlas
- PyMongo
- HTML
- JSON
- python-dotenv

## 3. Project Structure

flask_mongodb_assignment/
│
├── app.py
├── test_mongodb.py
├── data.json
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── templates/
│   ├── form.html
│   └── success.html
│
└── screenshots/

## 4. Task 1: Flask JSON API

The `/api` endpoint reads information from `data.json` using Python's JSON module.

It returns the records as a JSON response using Flask's `jsonify()` function.

API URL:

`http://127.0.0.1:5000/api`

## 5. Task 2: MongoDB Form Submission

The application provides an HTML form with three fields:

- Name
- Email
- Message

When the user submits the form:

1. Flask receives the submitted information.
2. The application validates the fields.
3. PyMongo inserts the information into MongoDB Atlas.
4. On successful insertion, the application redirects to the success page.
5. If an error occurs, the error is displayed on the same form page.

Success message:

**Data submitted successfully**

## 6. MongoDB Database Details

Database name: `flask_assignment`

Collection name: `submissions`

The submitted form records are stored as MongoDB documents.

## 7. How to Run the Project

1. Install Python.
2. Create and activate a virtual environment.
3. Install the required packages:

   `pip install -r requirements.txt`

4. Create a `.env` file containing your MongoDB Atlas connection string:

   `MONGO_URI=your_mongodb_connection_string`

5. Start the Flask application:

   `python app.py`

6. Open the application:

   `http://127.0.0.1:5000/`

7. Open the API:

   `http://127.0.0.1:5000/api`

## 8. Testing

The following tests were completed:

- Verified that the API returns all three JSON records.
- Verified that the HTML form displays correctly.
- Verified successful form submission.
- Verified that submitted information appears in MongoDB Atlas.
- Verified empty-field validation.
- Verified that the success page displays the required message.

## 9. Conclusion

The project successfully demonstrates Flask routing, JSON file handling, HTML form processing, input validation, MongoDB Atlas connectivity, and database insertion.

Git Repo Link: https://github.com/Noor-git-01/Tutedude_DevOps_Repo.git

## Git Assignment - Task 1

- Created GitHub repository.
- Configured SSH connection.
- Cloned and configured the project.
- Created username branch: Noorulla.
- Pushed Noorulla branch to GitHub.