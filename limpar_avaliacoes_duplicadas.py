import sqlite3

conn = sqlite3.connect("dalmas.db")
cursor = conn.cursor()

cursor.execute("""
DELETE FROM avaliacoes
WHERE id NOT IN
(
    SELECT MIN(id)
    FROM avaliacoes
    GROUP BY patrimonio
)
""")

removidas = cursor.rowcount

conn.commit()
conn.close()

print(f"{removidas} avaliações duplicadas removidas.")