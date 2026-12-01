# auditar_quantidade_tabelas.py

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

print("\n" + "="*70)
print("QUANTIDADE DE REGISTROS")
print("="*70)

for tabela in tabelas:

    cur.execute(
        f"SELECT COUNT(*) FROM {tabela}"
    )

    qtd = cur.fetchone()[0]

    print(
        f"{tabela:<25} {qtd:>10}"
    )

conn.close()