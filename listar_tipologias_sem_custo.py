import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT DISTINCT
    tipologia_encontrada
FROM classificacoes
WHERE tipologia_encontrada <> 'REVISAO_MANUAL'

EXCEPT

SELECT DISTINCT
    codigo_tipologia
FROM custos_referencia

ORDER BY 1
""")

faltantes = cursor.fetchall()

print()
print("TIPOLOGIAS SEM CUSTO CADASTRADO")
print("-" * 40)

for item in faltantes:

    print(item[0])

conn.close()