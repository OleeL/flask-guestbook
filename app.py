import sqlite3

from flask import Flask, redirect, render_template, request, url_for


def create_app():
    app = Flask(__name__)
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE messages (id INTEGER PRIMARY KEY, body TEXT NOT NULL)")

    @app.get("/")
    def home():
        rows = db.execute("SELECT body FROM messages ORDER BY id DESC").fetchall()
        return render_template("index.html", messages=rows)

    @app.post("/sign")
    def sign():
        message = request.form.get("message", "").strip()
        if not 1 <= len(message) <= 120:
            return "Enter a message between 1 and 120 characters.", 400

        with db:
            db.execute("INSERT INTO messages (body) VALUES (?)", (message,))
        return redirect(url_for("home"), code=303)

    return app
