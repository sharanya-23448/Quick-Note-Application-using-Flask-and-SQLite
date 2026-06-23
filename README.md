# Quick Note Application using Flask and SQLite

A simple Flask-based web application that allows users to create, save, and manage quick notes using an SQLite database.

## Features

* Add quick notes
* Store notes in SQLite database
* Display saved notes dynamically
* Flask backend integration
* Simple and responsive UI

## Technologies Used

* Python
* Flask
* SQLite
* HTML
* CSS

## Project Structure

Quick-Note-Application-using-Flask-and-SQLite/

│

├── app.py

├── notes.db

│

├── templates/

│ └── index.html

│

└── static/

└── style.css

## How to Run

1. Install Flask

pip install flask

2. Run the application

python app.py

3. Open browser

http://127.0.0.1:5000

## Functionality

* Users can create and save notes
* Notes are stored permanently in SQLite database
* Saved notes are displayed dynamically on the frontend
* Flask handles backend routing and database operations

## Database Table

CREATE TABLE notes (
id INTEGER PRIMARY KEY AUTOINCREMENT,
content TEXT
)

## Author

Sharanya Akula
