import sqlite3
import sys

from pathlib import Path

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

DB = PROJECT_ROOT / "dalmas.db"

conn = sqlite3.connect(str(DB))

cursor = conn.cursor()

colunas = [

    (
        "foto_encontrada",
        "INTEGER DEFAULT 0"
    ),

    (
        "classe_visual",
        "TEXT"
    ),

    (
        "caminho_foto",
        "TEXT"
    ),

    (
        "score_visual",
        "REAL DEFAULT 0"
    ),

    (
        "modelo_visual",
        "TEXT"
    ),

    (
        "validacao_visual",
        "TEXT"
    )

]

print()
print("=" * 60)
print("MIGRAÇÃO VISION AGENT")
print("=" * 60)

for nome, tipo in colunas:

    try:

        cursor.execute(
            f"""
            ALTER TABLE inteligencia_custos
            ADD COLUMN {nome} {tipo}
            """
        )

        print(f"[OK] {nome}")

    except Exception:

        print(f"[EXISTE] {nome}")

conn.commit()
conn.close()

print()
print("Migração concluída.")