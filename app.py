from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__, template_folder='templates',static_folder='static')

# Create database
def init_db():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# Home page
@app.route('/')
def home():

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()

    conn.close()

    return render_template('index.html', notes=notes)

# Add note
@app.route('/add_note', methods=['POST'])
def add_note():

    data = request.get_json()

    content = data['content']

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Note Saved Successfully"})


if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5000,debug=True)