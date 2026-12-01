import sqlite3
from pathlib import Path

bancos = [
    "dalmas.db",
    "dalmas_v4.db",
    "dalmas_backup_v4.db",
    "agents/dalmas.db",
    "agents/dalmas_v4.db"
]

print("\n" + "=" * 70)
print("VERIFICAÇÃO DE TIPOLOGIAS")
print("=" * 70)

for banco in bancos:

    if not Path(banco).exists():
        continue

    try:

        conn = sqlite3.connect(banco)
        cur = conn.cursor()

        cur.execute(
            "SELECT COUNT(*) FROM tipologias"
        )

        qtd = cur.fetchone()[0]

        print(
            f"{banco:<30} {qtd:>10}"
        )

        conn.close()

    except Exception as e:

        print(
            f"{banco:<30} ERRO"
        )

print("=" * 70)