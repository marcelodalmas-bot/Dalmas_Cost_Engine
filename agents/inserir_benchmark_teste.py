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

# Evita duplicidade de benchmark por país/tipologia
cur.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS idx_benchmark_unico
ON benchmark_mercado
(
    pais,
    tipologia
)
""")

benchmarks = [
    ("BR", "IE-SUB", 100000.00, "BRL", 3),
    ("BR", "ED-ADM", 500000.00, "BRL", 2),
    ("BR", "PV-CON", 20000.00, "BRL", 2),
    ("BR", "ED-IND", 750000.00, "BRL", 2),
    ("BR", "IE-ILU", 15000.00, "BRL", 2)
]

for b in benchmarks:

    pais, tipologia, preco, moeda, fontes = b

    cur.execute("""
    INSERT OR IGNORE INTO benchmark_mercado
    (
        pais,
        tipologia,
        preco_medio,
        moeda,
        quantidade_fontes
    )
    VALUES
    (
        ?, ?, ?, ?, ?
    )
    """,
    (
        pais,
        tipologia,
        preco,
        moeda,
        fontes
    ))

conn.commit()

cur.execute("""
SELECT
    pais,
    tipologia,
    preco_medio,
    moeda,
    quantidade_fontes
FROM benchmark_mercado
ORDER BY tipologia
""")

print()
print("=" * 60)
print("BENCHMARKS CADASTRADOS")
print("=" * 60)

for row in cur.fetchall():
    print(row)

print()

cur.execute("""
SELECT COUNT(*)
FROM benchmark_mercado
""")

print(
    "TOTAL DE BENCHMARKS:",
    cur.fetchone()[0]
)

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)