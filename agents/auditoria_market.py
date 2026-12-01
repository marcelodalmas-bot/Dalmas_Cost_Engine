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
print("AUDITORIA MARKET INTELLIGENCE")
print("=" * 60)

print()
print("TIPOLOGIAS SEM SCORE_MERCADO")
print()

for row in cur.execute("""
SELECT DISTINCT
    tipologia
FROM inteligencia_custos_v4
WHERE score_mercado = 0
ORDER BY tipologia
"""):
    print(row[0])

print()
print("TIPOLOGIAS COM BENCHMARK")
print()

for row in cur.execute("""
SELECT
    pais,
    tipologia,
    preco_medio,
    moeda
FROM benchmark_mercado
ORDER BY tipologia
"""):
    print(row)

print()
print("DISTRIBUICAO SCORE_MERCADO")
print()

for row in cur.execute("""
SELECT
    score_mercado,
    COUNT(*)
FROM inteligencia_custos_v4
GROUP BY score_mercado
ORDER BY score_mercado
"""):
    print(row)

print()
print("ATIVOS COM SCORE")
print()

for row in cur.execute("""
SELECT
    patrimonio,
    tipologia,
    score_mercado
FROM inteligencia_custos_v4
WHERE score_mercado > 0
ORDER BY patrimonio
"""):
    print(row)

conn.close()

print()
print("=" * 60)
print("FIM AUDITORIA")
print("=" * 60)