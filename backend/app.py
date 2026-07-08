"""
Backend for Adil Faisal's portfolio site.

- Serves the frontend (static HTML/CSS/JS)
- Exposes POST /api/contact which validates and stores messages in SQLite
- Exposes GET /api/messages (simple, unauthenticated — just for you to check
  submissions while developing; remove or protect before going fully public)

Run:
    pip install -r requirements.txt
    python app.py
Then open http://localhost:5000
"""

import sqlite3
import re
from datetime import datetime
from pathlib import Path

from flask import Flask, request, jsonify, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "frontend"
DB_PATH = BASE_DIR / "messages.db"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def init_db():
    """Create the messages table if it doesn't exist yet."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


# ---------- Frontend routes ----------

@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


# ---------- API routes ----------

@app.route("/api/contact", methods=["POST"])
def submit_contact():
    data = request.get_json(silent=True) or {}

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    message = (data.get("message") or "").strip()

    errors = {}
    if not name:
        errors["name"] = "Name is required."
    if not email:
        errors["email"] = "Email is required."
    elif not EMAIL_RE.match(email):
        errors["email"] = "That doesn't look like a valid email."
    if not message:
        errors["message"] = "Message can't be empty."
    elif len(message) > 2000:
        errors["message"] = "Message is too long (max 2000 characters)."

    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO messages (name, email, message, created_at) VALUES (?, ?, ?, ?)",
        (name, email, message, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()

    return jsonify({"ok": True, "message": "Thanks — your message has been sent."})


@app.route("/api/messages", methods=["GET"])
def list_messages():
    """Dev-only helper so you can see what's landed in the database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, name, email, message, created_at FROM messages ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
