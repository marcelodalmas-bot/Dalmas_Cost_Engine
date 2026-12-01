import sqlite3
import pandas as pd
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent / "dalmas_cost_engine.db"

conn = sqlite3.connect(DB_FILE)

try:

    df = pd.read_sql(
        """
        SELECT *
        FROM coletas_execucao
        ORDER BY id DESC
        """,
        conn
    )

    print("\n=== COLETAS EXECUTADAS ===\n")
    print(df)

except Exception as e:

    print(f"Erro: {e}")

finally:

    conn.close()