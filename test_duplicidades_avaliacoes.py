import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    COUNT(*)
FROM avaliacoes
GROUP BY patrimonio
HAVING COUNT(*) > 1
ORDER BY patrimonio
""")

dados = cursor.fetchall()

print()
print("PATRIMÔNIOS DUPLICADOS")
print("-" * 50)

for patrimonio, qtd in dados:

    print(
        f"{patrimonio} -> {qtd}"
    )

conn.close()