# auditar_paises.py

import sqlite3

conn = sqlite3.connect("dalmas.db")
cur = conn.cursor()

print("\nPAISES\n")

cur.execute("""
SELECT *
FROM paises
LIMIT 20
""")

for row in cur.fetchall():
    print(row)

conn.close()