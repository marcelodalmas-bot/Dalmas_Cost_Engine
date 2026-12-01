import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    foto_encontrada,
    classe_visual,
    score_visual
FROM inteligencia_custos
WHERE foto_encontrada = 1
""")

for row in cursor.fetchall():
    print(row)

conn.close()