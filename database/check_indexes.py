import sqlite3
import pandas as pd

conn = sqlite3.connect("dalmas_cost_engine.db")

print("\n=== TABELAS ===")
tables = pd.read_sql("""
SELECT name
FROM sqlite_master
WHERE type='table'
ORDER BY name
""", conn)

print(tables)

print("\n=== INDICES SINAPI ===")
try:
    idx_sinapi = pd.read_sql(
        "PRAGMA index_list('sinapi_2296')",
        conn
    )
    print(idx_sinapi)
except Exception as e:
    print("Erro:", e)

print("\n=== INDICES ICOCED ===")
try:
    idx_icoced = pd.read_sql(
        "PRAGMA index_list('co_icoced')",
        conn
    )
    print(idx_icoced)
except Exception as e:
    print("Erro:", e)

print("\n=== QUANTIDADE SINAPI ===")
try:
    print(
        pd.read_sql(
            "SELECT COUNT(*) AS total FROM sinapi_2296",
            conn
        )
    )
except Exception as e:
    print("Erro:", e)

print("\n=== QUANTIDADE ICOCED ===")
try:
    print(
        pd.read_sql(
            "SELECT COUNT(*) AS total FROM co_icoced",
            conn
        )
    )
except Exception as e:
    print("Erro:", e)

conn.close()