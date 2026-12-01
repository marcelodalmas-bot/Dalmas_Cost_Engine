# maturidade_engine.py

import sqlite3

conn = sqlite3.connect("dalmas.db")
cur = conn.cursor()

tabelas = [
    "paises",
    "tipologias",
    "tipologias_pais",
    "custos_referencia",
    "custos_normativos",
    "inteligencia_custos",
    "patrimonios"
]

print("\n" + "=" * 70)
print("MATURIDADE DALMAS COST ENGINE")
print("=" * 70)

for tabela in tabelas:

    cur.execute(
        f"SELECT COUNT(*) FROM {tabela}"
    )

    qtd = cur.fetchone()[0]

    print(f"{tabela:<25} {qtd:>10}")

print()

if (
    cur.execute(
        "SELECT COUNT(*) FROM tipologias"
    ).fetchone()[0] == 0
):
    print("⚠️ Tabela TIPOLOGIAS vazia")

if (
    cur.execute(
        "SELECT COUNT(*) FROM tipologias_pais"
    ).fetchone()[0] == 0
):
    print("⚠️ Tabela TIPOLOGIAS_PAIS vazia")

print()
print("✅ Banco operacional")
print("=" * 70)

conn.close()