from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Connect to SQLite and create a table if it doesn't exist
def init_db():
    conn = sqlite3.connect('assignment.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()  # Initialize the database

# Route to add a user
@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    conn = sqlite3.connect('assignment.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

    return jsonify({'message': 'User added successfully!'})

# Route to fetch all users
@app.route('/users', methods=['GET'])
def get_users():
    conn = sqlite3.connect('assignment.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()

    return jsonify(users)

if __name__ == '__main__':
    app.run(debug=True)
