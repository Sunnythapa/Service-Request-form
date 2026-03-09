from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# create database
def init_db():
    conn = sqlite3.connect('service.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        mobile TEXT,
        email TEXT,
        service TEXT,
        message TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route('/submit-request', methods=['POST'])
def submit_request():

    data = request.json

    name = data.get("name")
    mobile = data.get("mobile")
    email = data.get("email")
    service = data.get("service")
    message = data.get("message")

    if not name or not mobile or not email or not service:
        return jsonify({"message":"Invalid data"}),400

    conn = sqlite3.connect('service.db')
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO requests(name,mobile,email,service,message,created_at)
    VALUES(?,?,?,?,?,?)
    """,(name,mobile,email,service,message,datetime.now()))

    conn.commit()
    conn.close()

    return jsonify({"message":"Request Submitted Successfully"})


@app.route('/requests', methods=['GET'])
def get_requests():

    conn = sqlite3.connect('service.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM requests")

    rows = cursor.fetchall()

    requests=[]

    for r in rows:
        requests.append({
            "id":r[0],
            "name":r[1],
            "mobile":r[2],
            "email":r[3],
            "service":r[4],
            "message":r[5],
            "created_at":r[6]
        })

    conn.close()

    return jsonify(requests)


if __name__ == "__main__":
    app.run(debug=True)