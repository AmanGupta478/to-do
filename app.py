from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)  # Allow frontend to call the API from a different port

DB_PATH = "todos.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Return rows as dicts
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                title   TEXT    NOT NULL,
                done    INTEGER NOT NULL DEFAULT 0,
                created TEXT    NOT NULL DEFAULT (datetime('now'))
            )
        """)
        conn.commit()


@app.route("/", methods=["GET"])
def serve_index():
    return send_from_directory(".", "index.html")


# ── GET /todos  ── list all tasks ─────────────────────────────────────────────
@app.route("/todos", methods=["GET"])
def list_todos():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM todos ORDER BY created DESC"
        ).fetchall()
    return jsonify([dict(r) for r in rows])


# ── POST /todos  ── create a task ─────────────────────────────────────────────
@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    title = (data or {}).get("title", "").strip()
    if not title:
        return jsonify({"error": "title is required"}), 400
    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO todos (title) VALUES (?)", (title,)
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?", (cur.lastrowid,)
        ).fetchone()
    return jsonify(dict(row)), 201


# ── PATCH /todos/<id>  ── toggle done ─────────────────────────────────────────
@app.route("/todos/<int:todo_id>", methods=["PATCH"])
def update_todo(todo_id):
    data = request.get_json(silent=True) or {}
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
        if not row:
            return jsonify({"error": "not found"}), 404
        done = data.get("done", not bool(row["done"]))
        conn.execute(
            "UPDATE todos SET done = ? WHERE id = ?", (int(done), todo_id)
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
    return jsonify(dict(row))


# ── DELETE /todos/<id>  ── delete a task ──────────────────────────────────────
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT id FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
        if not row:
            return jsonify({"error": "not found"}), 404
        conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
        conn.commit()
    return jsonify({"deleted": todo_id})


if __name__ == "__main__":
    init_db()
    print("Flask To-Do API running at http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
