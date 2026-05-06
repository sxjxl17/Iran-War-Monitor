from flask import request, redirect
from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()

    if request.method == "POST":

        # TOP EVENT FORM
        if "event_title" in request.form:
            title = request.form["event_title"]
            desc = request.form["event_desc"]
            source = request.form["event_source"]
            url = request.form["event_url"]

            cursor.execute("""
            INSERT INTO top_events (title, description, source, url, date)
            VALUES (?, ?, ?, ?, datetime('now'))
            """, (title, desc, source, url))

        # FORECAST FORM
        if "forecast_text" in request.form:
            text = request.form["forecast_text"]
            prob = request.form["forecast_prob"]

            cursor.execute("""
            INSERT INTO forecasts (insight, probability, date)
            VALUES (?, ?, datetime('now'))
            """, (text, prob))

        conn.commit()
        conn.close()

        return redirect("/admin")

    conn.close()
    return render_template("admin.html")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/west-asia")
def west_asia():
    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT title, source, published_at, url
    FROM news
    ORDER BY published_at DESC
    """)
    news = cursor.fetchall()

    cursor.execute("SELECT * FROM top_events ORDER BY date DESC")
    top_events = cursor.fetchall()

    cursor.execute("SELECT * FROM forecasts ORDER BY date DESC")
    forecasts = cursor.fetchall()
    conn.close()

    return render_template(
    "west_asia.html",
    news=news,
    top_events=top_events,
    forecasts=forecasts
)

@app.route("/coming-soon")
def coming_soon():
    return render_template("coming_soon.html")



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)