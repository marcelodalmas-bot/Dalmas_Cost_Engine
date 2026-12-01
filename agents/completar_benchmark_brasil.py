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
print("COMPLEMENTO BENCHMARK BRASIL")
print("=" * 60)

benchmarks = [

    # existentes
    ("BR", "ED-ADM", 3200.0, "BRL", 2),
    ("BR", "ED-IND", 3300.0, "BRL", 2),
    ("BR", "EST-COB", 950.0, "BRL", 2),
    ("BR", "FC-MUR", 550.0, "BRL", 2),
    ("BR", "IE-ILU", 500.0, "BRL", 2),
    ("BR", "IE-SUB", 1300.0, "BRL", 3),
    ("BR", "OC-DIQ", 750.0, "BRL", 2),
    ("BR", "PV-CON", 220.0, "BRL", 2),

    # novos
    ("BR", "ED-FRI", 2800.0, "BRL", 2),
    ("BR", "ED-LOG", 2400.0, "BRL", 2),
    ("BR", "IA-PTAR", 4500.0, "BRL", 2),
    ("BR", "IE-BOM", 1600.0, "BRL", 2),
    ("BR", "IE-CAL", 900.0, "BRL", 2),
    ("BR", "IE-CCM", 1500.0, "BRL", 2),
    ("BR", "IE-COM", 1200.0, "BRL", 2),
    ("BR", "IH-PRK", 1800.0, "BRL", 2),
    ("BR", "REVISAO_MANUAL", 1000.0, "BRL", 1),
]

for item in benchmarks:

    pais, tipologia, preco, moeda, fontes = item

    cur.execute("""
    DELETE FROM benchmark_mercado
    WHERE pais = ?
    AND tipologia = ?
    """,
    (
        pais,
        tipologia
    ))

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
    """,
    (
        pais,
        tipologia,
        preco,
        moeda,
        fontes
    ))

conn.commit()

print()
print("BENCHMARKS BR CARREGADOS")
print()

for row in cur.execute("""
SELECT
    pais,
    tipologia,
    preco_medio
FROM benchmark_mercado
WHERE pais = 'BR'
ORDER BY tipologia
"""):
    print(row)

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)