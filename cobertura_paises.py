# cobertura_paises.py

import sqlite3

conn = sqlite3.connect("dalmas.db")
cur = conn.cursor()

print("\nCOBERTURA POR PAÍS\n")

cur.execute("""
SELECT
    codigo,
    nome
FROM paises
ORDER BY codigo
""")

for pais, nome in cur.fetchall():

    cur.execute("""
        SELECT COUNT(*)
        FROM tipologias_pais
        WHERE pais_codigo = ?
    """, (pais,))

    qtd = cur.fetchone()[0]

    print(
        f"{pais} - {nome:<15} {qtd:>5}"
    )

conn.close()