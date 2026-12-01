import sqlite3
from pathlib import Path

DB = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "dalmas_v4.db"
)

conn = sqlite3.connect(str(DB))
cur = conn.cursor()

print()
print("=" * 60)
print("TIPOLOGIAS SEM SCORE")
print("=" * 60)

cur.execute("""
SELECT
    patrimonio,
    tipologia,
    custo_sugerido,
    score_mercado
FROM inteligencia_custos_v4
WHERE score_mercado = 0
ORDER BY tipologia, patrimonio
""")

for row in cur.fetchall():
    print(row)

conn.close()