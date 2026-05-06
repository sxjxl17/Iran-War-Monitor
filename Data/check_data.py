import sqlite3

conn = sqlite3.connect("news.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM forecasts WHERE id = 1")

rows = cursor.fetchall()

for row in rows:
    print()
    print(row)

conn.close()