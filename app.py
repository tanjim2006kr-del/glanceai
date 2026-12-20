from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "glanceai-secret-key-2026"
DB_NAME = "waitlist.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS waitlist (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            plan TEXT NOT NULL,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

WIDGETS = [
    {
        "title": "Voice-to-Action",
        "desc": "5-second lock-screen voice note becomes a task, event, or email draft.",
        "color": "purple",
        "icon": "🎤"
    },
    {
        "title": "Snap & Translate",
        "desc": "1-tap camera or clipboard scan for instant translation inside the widget.",
        "color": "orange",
        "icon": "📷"
    },
    {
        "title": "Daily Briefing",
        "desc": "Live schedule and unread summary right on your home screen. Saves ~40 min/week.",
        "color": "teal",
        "icon": "☀️"
    },
    {
        "title": "Custom Shortcuts",
        "desc": "Pin favorite AI prompts (GPT, Claude, Gemini) and share setups with one link.",
        "color": "blue",
        "icon": "⚡"
    }
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/features")
def features():
    return render_template("features.html", widgets=WIDGETS)

@app.route("/pricing")
def pricing():
    return render_template("pricing.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        plan = request.form.get("plan", "Pro")
        message = request.form.get("message", "").strip()

        if not name or not email or "@" not in email:
            flash("Please enter a valid name and email address.", "error")
            return redirect(url_for("contact"))

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO waitlist (name, email, plan, message) VALUES (?, ?, ?, ?)",
            (name, email, plan, message)
        )
        conn.commit()
        conn.close()

        flash("Thank you! You have been added to the GlanceAI waitlist.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 60501))
    app.run(host="0.0.0.0", port=port)
