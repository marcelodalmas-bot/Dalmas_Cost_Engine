import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
PRAGMA table_info(
    inteligencia_custos
)
""")

for row in cursor.fetchall():
    print(row)

conn.close()