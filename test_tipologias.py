import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    codigo,
    nome_pt,
    classe
FROM tipologias_master
ORDER BY codigo
""")

rows = cursor.fetchall()

print("TIPOLOGIAS CADASTRADAS")

for row in rows:
    print(row)

print(f"\nTotal: {len(rows)}")

conn.close()