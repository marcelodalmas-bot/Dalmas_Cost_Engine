import sqlite3
from pathlib import Path

# =====================================================
# CONFIGURACAO
# =====================================================

DB = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "dalmas_v4.db"
)

# =====================================================
# BENCHMARKS COLOMBIA (COP)
# =====================================================
#
# Valores INICIAIS para homologação.
# Devem ser substituídos posteriormente por
# preços reais de mercado colombiano.
#
# =====================================================

benchmarks = [

    ("CO", "IE-SUB", 5300000.00, "COP", 3),
    ("CO", "PV-CON", 800000.00, "COP", 2),
    ("CO", "ED-ADM", 12000000.00, "COP", 2),
    ("CO", "ED-IND", 15000000.00, "COP", 2),
    ("CO", "IE-ILU", 1800000.00, "COP", 2),

    ("CO", "FC-MUR", 2500000.00, "COP", 2),
    ("CO", "OC-DIQ", 2200000.00, "COP", 2),
    ("CO", "EST-COB", 4500000.00, "COP", 2),

]

# =====================================================
# CONEXAO
# =====================================================

conn = sqlite3.connect(str(DB))
cur = conn.cursor()

print()
print("=" * 60)
print("CARGA BENCHMARK COLOMBIA")
print("=" * 60)

# =====================================================
# REMOCAO APENAS COLOMBIA
# =====================================================

cur.execute("""
DELETE FROM benchmark_mercado
WHERE pais = 'CO'
""")

# =====================================================
# INSERCAO
# =====================================================

for benchmark in benchmarks:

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
    """, benchmark)

conn.commit()

# =====================================================
# CONSULTA
# =====================================================

print()
print("BENCHMARKS COLOMBIANOS")
print()

cur.execute("""
SELECT
    pais,
    tipologia,
    preco_medio,
    moeda
FROM benchmark_mercado
WHERE pais = 'CO'
ORDER BY tipologia
""")

for row in cur.fetchall():

    pais, tipologia, preco, moeda = row

    print(
        f"{pais} | "
        f"{tipologia:<10} | "
        f"{preco:,.0f} {moeda}"
    )

# =====================================================
# TOTAL
# =====================================================

cur.execute("""
SELECT COUNT(*)
FROM benchmark_mercado
WHERE pais = 'CO'
""")

total = cur.fetchone()[0]

print()
print("=" * 60)
print(f"TOTAL COLOMBIA: {total}")
print("=" * 60)

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)