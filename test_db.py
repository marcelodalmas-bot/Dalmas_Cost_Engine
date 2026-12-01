import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    codigo,
    nome,
    idioma,
    moeda
FROM paises
ORDER BY codigo
""")

rows = cursor.fetchall()

print("\nPAÍSES CADASTRADOS\n")

for row in rows:
    print(row)

print(f"\nTotal: {len(rows)} países")

conn.close()