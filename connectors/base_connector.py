"""
DALMAS COST ENGINE
Base Connector

Funcionalidades comuns para todos os conectores LATAM:

- SQLite
- Índices
- Catálogo de fontes
- Exportação CSV
- Filtro de duplicidade
- Logging
"""

from datetime import datetime
from pathlib import Path
import logging
import sqlite3

import pandas as pd


class BaseConnector:

    ROOT_DIR = Path(__file__).resolve().parent.parent

    DB_FILE = (
        ROOT_DIR /
        "database" /
        "dalmas_cost_engine.db"
    )

    def __init__(self):

        logging.basicConfig(
            level=logging.INFO,
            format=(
                "%(asctime)s | "
                "%(levelname)s | "
                "%(message)s"
            )
        )

    # ==========================================
    # CONEXÃO SQLITE
    # ==========================================

    def get_connection(self):

        self.DB_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        return sqlite3.connect(
            self.DB_FILE
        )

    # ==========================================
    # CATÁLOGO DE FONTES
    # ==========================================

    def ensure_catalog_table(
        self,
        conn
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

        conn.commit()

    def update_catalog(
        self,
        conn,
        indicador_codigo,
        pais_codigo,
        tabela_sqlite,
        fonte_oficial,
        total_registros
    ):

        self.ensure_catalog_table(conn)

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

        VALUES (
            ?, ?, ?, ?, ?, ?, ?
        )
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

    # ==========================================
    # EXPORTAÇÃO CSV
    # ==========================================

    def export_csv(
        self,
        df,
        csv_file
    ):

        csv_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            csv_file,
            sep=";",
            encoding="utf-8-sig",
            index=False
        )

        logging.info(
            "CSV exportado: %s",
            csv_file
        )

    # ==========================================
    # FILTRO DE EXISTENTES
    # ==========================================

    def filter_existing(
        self,
        conn,
        df,
        table_name,
        key_columns
    ):

        try:

            keys = ",".join(key_columns)

            existentes = pd.read_sql(
                f"""
                SELECT {keys}
                FROM {table_name}
                """,
                conn
            )

        except Exception:

            return df

        if existentes.empty:

            return df

        df = df.merge(
            existentes,
            on=key_columns,
            how="left",
            indicator=True
        )

        df = (
            df[df["_merge"] == "left_only"]
            .drop(columns="_merge")
        )

        return df

    # ==========================================
    # REGISTRO EXECUÇÃO
    # ==========================================

    def log_rows(
        self,
        text,
        df
    ):

        logging.info(
            "%s: %s",
            text,
            len(df)
        )