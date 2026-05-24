from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    cur.execute("SELECT COUNT(*) FROM coffees")
    count = cur.fetchone()[0]

    if count == 0:
        cur.executemany(
            "INSERT INTO coffees (name, votes) VALUES (?, ?)",
            [
                ("Cappuccino", 0),
                ("Latte", 0),
                ("Espresso", 0),
                ("Cold Coffee", 0),
                ("Mocha", 0)
            ]
        )

    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM coffees")
    coffees = cur.fetchall()

    conn.close()
    return render_template("index.html", coffees=coffees)

@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)