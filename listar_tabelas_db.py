# listar_tabelas_db.py

import sqlite3

conn = sqlite3.connect("dalmas.db")
cur = conn.cursor()

print("\n" + "=" * 70)
print("TABELAS DO BANCO")
print("=" * 70)

cur.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
ORDER BY name
""")

tabelas = cur.fetchall()

for t in tabelas:
    print(t[0])

print("\nTotal:", len(tabelas))

conn.close()