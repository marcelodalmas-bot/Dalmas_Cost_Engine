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

cur.execute("""
SELECT
    i.patrimonio,
    i.tipologia,
    i.pais,
    i.moeda,
    i.custo_sugerido,
    b.pais,
    b.preco_medio
FROM inteligencia_custos_v4 i
LEFT JOIN benchmark_mercado b
       ON b.tipologia = i.tipologia
      AND b.pais = i.pais
WHERE i.tipologia IN
(
    'EST-COB',
    'FC-MUR',
    'OC-DIQ'
)
ORDER BY i.tipologia
""")

for row in cur.fetchall():
    print(row)

conn.close()