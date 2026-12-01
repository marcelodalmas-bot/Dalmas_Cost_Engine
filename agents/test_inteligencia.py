import sqlite3

conn = sqlite3.connect("../dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    tipologia,
    custo_sugerido,
    confianca,
    fonte_principal
FROM inteligencia_custos
ORDER BY patrimonio
LIMIT 10
""")

for row in cursor.fetchall():
    print(row)

conn.close()