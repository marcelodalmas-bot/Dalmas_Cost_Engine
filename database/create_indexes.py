import sqlite3

conn = sqlite3.connect("dalmas_cost_engine.db")

cur = conn.cursor()

cur.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS idx_sinapi_2296
ON sinapi_2296 (
    periodo_codigo,
    variavel_codigo
)
""")

cur.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS idx_co_icoced
ON co_icoced (
    ano,
    mes
)
""")

conn.commit()

print("✅ Índices criados com sucesso.")

conn.close()