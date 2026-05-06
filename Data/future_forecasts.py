import sqlite3
from datetime import datetime

conn = sqlite3.connect("news.db")
cursor = conn.cursor()

# ADD FORECAST
cursor.execute("""
INSERT INTO forecasts (insight, probability, date)
VALUES (?, ?, ?)
""", (
    "US, Israel may resume strikes on Iran this month.",
    "45%",
    datetime.now().strftime("%Y-%m-%d %H:%M")
))

conn.commit()
conn.close()

print("Inserted")