import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT COUNT(*)
FROM classificacoes
""")

total = cursor.fetchone()[0]

print(f"Total classificações: {total}")

conn.close()