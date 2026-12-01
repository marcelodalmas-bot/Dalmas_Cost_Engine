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
print("RESET BENCHMARK MERCADO")
print("=" * 60)

# Limpa benchmarks antigos

cur.execute("""
DELETE FROM benchmark_mercado
""")

# Benchmarks calibrados
benchmarks = [

    ("BR", "IE-SUB", 1300.0, "BRL", 3),
    ("BR", "PV-CON", 220.0, "BRL", 2),
    ("BR", "ED-ADM", 3200.0, "BRL", 2),
    ("BR", "ED-IND", 3300.0, "BRL", 2),
    ("BR", "IE-ILU", 500.0, "BRL", 2)

]

for linha in benchmarks:

    cur.execute("""
    INSERT INTO benchmark_mercado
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
    """, linha)

conn.commit()

print()
print("BENCHMARKS CARREGADOS")
print()

for row in cur.execute("""
SELECT
    pais,
    tipologia,
    preco_medio
FROM benchmark_mercado
ORDER BY tipologia
"""):
    print(row)

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)