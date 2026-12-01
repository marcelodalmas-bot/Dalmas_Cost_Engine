import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
DELETE FROM fotos
WHERE id NOT IN
(
    SELECT MIN(id)
    FROM fotos
    GROUP BY hash_arquivo
)
""")

apagadas = cursor.rowcount

conn.commit()
conn.close()

print(
    f"{apagadas} duplicatas removidas."
)