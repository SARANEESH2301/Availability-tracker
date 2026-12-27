import os
import sqlite3
from contextlib import closing

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
app.config["DATABASE"] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "team.db")

SAMPLE_MEMBERS = [
    ("Asha Raman", "Product Manager", 1),
    ("Daniel Okafor", "Backend Developer", 1),
    ("Mei Lin", "UI Designer", 0),
    ("Carlos Mendes", "Frontend Developer", 1),
    ("Priya Nair", "QA Engineer", 0),
    ("Tom Becker", "DevOps Engineer", 1),
]


def connect():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(connect()) as conn, conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS members (
                   id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   role TEXT NOT NULL,
                   available INTEGER NOT NULL CHECK (available IN (0, 1))
               )"""
        )
        # Seed only an empty table, so restarts keep your changes.
        if conn.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO members (name, role, available) VALUES (?, ?, ?)",
                SAMPLE_MEMBERS,
            )


def to_dict(row):
    return {**dict(row), "available": bool(row["available"])}


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/members")
def list_members():
    with closing(connect()) as conn:
        rows = conn.execute("SELECT * FROM members ORDER BY id").fetchall()
    return jsonify([to_dict(row) for row in rows])


@app.patch("/members/<int:member_id>")
def update_member(member_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("available"), bool):
        return jsonify(error="'available' must be true or false"), 400

    with closing(connect()) as conn, conn:
        cursor = conn.execute(
            "UPDATE members SET available = ? WHERE id = ?",
            (data["available"], member_id),
        )
        if cursor.rowcount == 0:
            return jsonify(error="Member not found"), 404
        row = conn.execute("SELECT * FROM members WHERE id = ?", (member_id,)).fetchone()
    return jsonify(to_dict(row))


init_db()

if __name__ == "__main__":
    app.run()
