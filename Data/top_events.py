import sqlite3
from datetime import datetime

conn = sqlite3.connect("news.db")
cursor = conn.cursor()

# ADD TOP EVENT
cursor.execute("""
INSERT INTO top_events (title, description, source, url, date)
VALUES (?, ?, ?, ?, ?)
""", (
    "Iranian drone hits UAE's Fujiara Oil Industry Zone. Major fire broken out.",
    "Al Hilal City - May 4 - 8:55 PM IST",
    "Reuters",
    "https://www.bing.com/ck/a?!&&p=fbad01ff0b915289b4f0411bdf532abcb90c98fa532c8903a42b181840414ce3JmltdHM9MTc3NzkzOTIwMA&ptn=3&ver=2&hsh=4&fclid=378e64c0-74c1-6258-2104-73f375a3637e&psq=reuters+fujaira+oil&u=a1aHR0cHM6Ly93d3cucmV1dGVycy5jb20vd29ybGQvbWlkZGxlLWVhc3QvdWFlcy1mdWphaXJhaC1zYXlzLWZpcmUtYnJlYWtzLW91dC1wZXRyb2xldW0tY29tcGxleC1hZnRlci1pcmFuaWFuLWRyb25lLWF0dGFjay0yMDI2LTA1LTA0Lw",
    datetime.now().strftime("%Y-%m-%d %H:%M")
))

print("Inserted")
conn.commit()
conn.close()

