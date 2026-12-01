import sqlite3
from pathlib import Path

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

DB = BASE_DIR / "dalmas_v4.db"

conn = sqlite3.connect(str(DB))

conn.execute("""
CREATE TABLE IF NOT EXISTS benchmark_mercado (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais TEXT NOT NULL,

    tipologia TEXT NOT NULL,

    preco_medio REAL,

    moeda TEXT NOT NULL,

    quantidade_fontes INTEGER DEFAULT 0,

    data_referencia DATETIME
        DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print()
print("=" * 60)
print("BENCHMARK_MERCADO CRIADA")
print("=" * 60)