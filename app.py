"""
University Website Backend
---------------------------
Simple Flask + SQLite backend (no MongoDB needed).
Handles:
  1. Contact form submissions  -> /api/contact
  2. Blog comments             -> /api/comments

Also serves the existing website files (index.html, about.html, etc.)
so everything runs from ONE place - no CORS issues, no separate setup.

Run with:
    python app.py

Then open: http://127.0.0.1:5000
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")
ADMIN_TOKEN = os.environ.get("ADMIN_TOKEN", "admin123")  # change this in production

app = Flask(__name__, static_folder=BASE_DIR, static_url_path="")
CORS(app)


# ---------------------------------------------------------------------------
# Database helpers
# ---------------------------------------------------------------------------
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT,
            phone TEXT,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS blog_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            comment TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Serve the website (frontend) files
# ---------------------------------------------------------------------------
@app.route("/")
def serve_index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/<path:filename>")
def serve_static(filename):
    # Don't let this route swallow API calls
    if filename.startswith("api/"):
        return jsonify({"error": "Not found"}), 404
    return send_from_directory(BASE_DIR, filename)


# ---------------------------------------------------------------------------
# Contact form API
# ---------------------------------------------------------------------------
@app.route("/api/contact", methods=["POST"])
def add_contact():
    data = request.get_json(silent=True) or request.form

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    subject = (data.get("subject") or "").strip()
    phone = (data.get("phone") or "").strip()
    message = (data.get("message") or "").strip()

    if not name or not email or not message:
        return jsonify({"success": False, "error": "Name, email and message are required"}), 400

    conn = get_db()
    conn.execute(
        """INSERT INTO contact_messages (name, email, subject, phone, message, created_at)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (name, email, subject, phone, message, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()

    return jsonify({"success": True, "message": "Message submitted successfully!"})


@app.route("/api/contact", methods=["GET"])
def list_contacts():
    # Simple token protection so random log na dekh paaye
    token = request.args.get("token")
    if token != ADMIN_TOKEN:
        return jsonify({"error": "Unauthorized. ?token=... zaroori hai"}), 401

    conn = get_db()
    rows = conn.execute("SELECT * FROM contact_messages ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


# ---------------------------------------------------------------------------
# Blog comments API
# ---------------------------------------------------------------------------
@app.route("/api/comments", methods=["POST"])
def add_comment():
    data = request.get_json(silent=True) or request.form

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    comment = (data.get("comment") or "").strip()

    if not name or not comment:
        return jsonify({"success": False, "error": "Name aur comment zaroori hai"}), 400

    conn = get_db()
    conn.execute(
        "INSERT INTO blog_comments (name, email, comment, created_at) VALUES (?, ?, ?, ?)",
        (name, email, comment, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()

    return jsonify({"success": True, "message": "Comment post ho gaya!"})


@app.route("/api/comments", methods=["GET"])
def list_comments():
    conn = get_db()
    rows = conn.execute("SELECT * FROM blog_comments ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    init_db()
    print("Database ready ->", DB_PATH)
    print("Admin token (contact messages dekhne ke liye):", ADMIN_TOKEN)
    import os

port = int(os.environ.get("PORT", 5000))

app.run(
    host="0.0.0.0",
    port=port,
    debug=False
)
