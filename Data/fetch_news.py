import requests
import sqlite3

API_KEY = "b23453875dd6404eaa1ad598d236d8ec"

# Connect to database
conn = sqlite3.connect("news.db")
cursor = conn.cursor()

# Create table (with UNIQUE title to avoid duplicates)
cursor.execute("""
CREATE TABLE IF NOT EXISTS news (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT UNIQUE,
    source TEXT,
    published_at TEXT,
    url TEXT
)
""")

urll = f"https://newsapi.org/v2/everything?q=america OR israel OR gaza OR lebanon OR hezbollah OR iran OR iran war OR war OR hormuz OR oil OR saudi OR india OR yemen OR Qatar OR UAE OR tehran OR ayatollah OR turkey OR us OR usa OR ceasefire&from=2026-05-04&language=en&apiKey={API_KEY}"

response = requests.get(urll)
data = response.json()

articles = data["articles"]

for article in articles:
    title = article["title"]
    source = article["source"]["name"]
    published_at = article["publishedAt"]
    url = article["url"]

    try:
        cursor.execute("""
        INSERT INTO news (title, source, published_at, url)
        VALUES (?, ?, ?, ?)
        """, (title, source, published_at, url))
    except:
        pass   # skip duplicate

conn.commit()
conn.close()

print("Data stored successfully.")