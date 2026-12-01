import sqlite3

conn = sqlite3.connect("dalmas_cost_engine.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS indicadores_fontes_latam (

    indicador_codigo TEXT PRIMARY KEY,

    pais_codigo TEXT NOT NULL,

    tabela_sqlite TEXT NOT NULL,

    fonte_oficial TEXT,

    ultima_coleta DATETIME,

    total_registros INTEGER,

    status TEXT
)
""")

conn.commit()

print("✅ Tabela indicadores_fontes_latam criada")

conn.close()