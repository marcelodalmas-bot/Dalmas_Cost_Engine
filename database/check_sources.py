import sqlite3
import pandas as pd
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

DB_FILE = ROOT_DIR / "dalmas_cost_engine.db"

conn = sqlite3.connect(DB_FILE)

try:

    df = pd.read_sql(
        """
        SELECT
            indicador_codigo,
            pais_codigo,
            tabela_sqlite,
            fonte_oficial,
            ultima_coleta,
            total_registros,
            status
        FROM indicadores_fontes_latam
        ORDER BY indicador_codigo
        """,
        conn
    )

    print("\n=== INDICADORES LATAM ===\n")

    if df.empty:

        print(
            "Tabela existe, mas não possui registros."
        )

    else:

        print(df)

        print(
            f"\nTotal de fontes: {len(df)}"
        )

except Exception as e:

    print(
        f"Erro: {e}"
    )

finally:

    conn.close()