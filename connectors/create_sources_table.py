def update_catalog(
    self,
    conn,
    indicador_codigo,
    pais_codigo,
    tabela_sqlite,
    fonte_oficial,
    total_registros
):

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

    conn.execute("""
    INSERT OR REPLACE INTO
    indicadores_fontes_latam (

        indicador_codigo,
        pais_codigo,
        tabela_sqlite,
        fonte_oficial,
        ultima_coleta,
        total_registros,
        status

    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        indicador_codigo,
        pais_codigo,
        tabela_sqlite,
        fonte_oficial,
        datetime.now(),
        total_registros,
        "ATIVO"
    ))

    conn.commit()