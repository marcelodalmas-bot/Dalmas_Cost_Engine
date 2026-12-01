import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT

    tipologia,
    fonte,
    faixa_min,
    faixa_max

FROM custos_normativos
""")

for row in cursor.fetchall():

    print(row)

conn.close()