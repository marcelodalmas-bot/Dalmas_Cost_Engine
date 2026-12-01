import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    descricao,
    area,
    unidade,
    tipologia
FROM patrimonios
LIMIT 10
""")

for row in cursor.fetchall():

    print(row)

conn.close()