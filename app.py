from flask import Flask, render_template, jsonify
import sqlite3
import requests
import random

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate")
def generate_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes",
            timeout=10
        )
        response.raise_for_status()

        quotes = response.json()["quotes"]
        selected = random.choice(quotes)

        quote = selected["quote"]
        author = selected["author"]

        conn = sqlite3.connect("quotes.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()
        conn.close()

        return jsonify({
            "quote": quote,
            "author": author
        })

    except requests.RequestException:
        return jsonify({"error": "Unable to fetch quote"}), 502


@app.route("/history")
def history():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM quotes ORDER BY id DESC"
    )

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {"id": r[0], "quote": r[1], "author": r[2]}
        for r in rows
    ])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)