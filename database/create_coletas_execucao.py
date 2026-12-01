import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent / "dalmas_cost_engine.db"

conn = sqlite3.connect(DB_FILE)

conn.execute("""
CREATE TABLE IF NOT EXISTS coletas_execucao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    indicador_codigo TEXT NOT NULL,

    inicio_execucao DATETIME,

    fim_execucao DATETIME,

    registros_extraidos INTEGER,

    registros_inseridos INTEGER,

    status TEXT,

    erro TEXT
)
""")

conn.commit()

print("✅ Tabela coletas_execucao criada.")

conn.close()