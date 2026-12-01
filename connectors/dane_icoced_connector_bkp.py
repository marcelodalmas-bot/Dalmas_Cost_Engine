"""
DALMAS COST ENGINE
DANE ICOCED Connector

Fonte:
DANE

Indicador:
ICOCED

Tabela SQLite:
co_icoced
"""

from datetime import datetime
from pathlib import Path
import logging
import sqlite3
import re

import pandas as pd
import requests


class DaneIcocedConnector:

    ICOCED_PAGE = (
        "https://www.dane.gov.co/index.php/"
        "estadisticas-por-tema/"
        "precios-y-costos/"
        "indice-de-costos-de-la-construccion-de-edificaciones-icoced"
    )

    ROOT_DIR = Path(__file__).resolve().parent.parent

    DB_FILE = (
        ROOT_DIR
        / "database"
        / "dalmas_cost_engine.db"
    )

    CSV_FILE = (
        ROOT_DIR
        / "data"
        / "raw"
        / "co_icoced.csv"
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

    # ==================================================
    # DESCOBERTA DO ANEXO
    # ==================================================

    def discover_latest_file(self):

        logging.info(
            "Localizando último anexo ICOCED"
        )

        response = requests.get(
            self.ICOCED_PAGE,
            timeout=60
        )

        response.raise_for_status()

        matches = re.findall(
            r'https://www\.dane\.gov\.co/files/operaciones/ICOCED/anex-ICOCED-[^"]+\.xlsx',
            response.text,
            flags=re.IGNORECASE
        )

        if matches:

            file_url = matches[0]

            logging.info(
                "Anexo localizado (URL completa): %s",
                file_url
            )

            return file_url

        matches = re.findall(
            r'anex-ICOCED-[A-Za-z0-9_-]+\.xlsx',
            response.text,
            flags=re.IGNORECASE
        )

        if matches:

            filename = matches[0]

            file_url = (
                "https://www.dane.gov.co/files/"
                "operaciones/ICOCED/"
                f"{filename}"
            )

            logging.info(
                "Anexo localizado (arquivo): %s",
                file_url
            )

            return file_url

        raise RuntimeError(
            "Nenhum anexo ICOCED encontrado"
        )

    # ==================================================
    # EXTRAÇÃO
    # ==================================================

    def extract(self):

        logging.info(
            "Baixando ICOCED"
        )

        file_url = (
            self.discover_latest_file()
        )

        df = pd.read_excel(
            file_url,
            sheet_name="Anexo 1",
            header=None
        )

        df = df.iloc[11:, 0:6].copy()

        df.columns = [
            "ano",
            "mes",
            "indice",
            "variacao_mensal",
            "variacao_ano",
            "variacao_anual"
        ]

        df["ano"] = df["ano"].ffill()

        df["mes"] = (
            df["mes"]
            .astype(str)
            .str.strip()
        )
        df["ano"] = pd.to_numeric(
            df["ano"],
            errors="coerce"
        ).astype("Int64")

        for campo in [
            "indice",
            "variacao_mensal",
            "variacao_ano",
            "variacao_anual"
        ]:

            df[campo] = pd.to_numeric(
                df[campo],
                errors="coerce"
            )

        df = df.dropna(
            subset=[
                "ano",
                "mes"
            ]
        )

        df = df.drop_duplicates(
            subset=[
                "ano",
                "mes"
            ],
            keep="last"
        )

        df["data_coleta"] = (
            datetime.now().isoformat()
        )

        logging.info(
            "Registros extraídos: %s",
            len(df)
        )

        return df

    # ==================================================
    # BANCO
    # ==================================================

    def ensure_database(
        self,
        conn
    ):

        conn.execute("""
        CREATE TABLE IF NOT EXISTS co_icoced (

            ano INTEGER NOT NULL,
            mes TEXT NOT NULL,

            indice REAL,
            variacao_mensal REAL,
            variacao_ano REAL,
            variacao_anual REAL,

            data_coleta TEXT
        )
        """)

        conn.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_co_icoced
        ON co_icoced (
            ano,
            mes
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS indicadores_fontes_latam (

            indicador_codigo TEXT PRIMARY KEY,

            pais_codigo TEXT NOT NULL,

            tabela_sqlite TEXT NOT NULL,

            fonte_oficial TEXT,

            ultima_coleta TEXT,

            total_registros INTEGER,

            status TEXT
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS coletas_execucao (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            indicador_codigo TEXT NOT NULL,

            inicio_execucao TEXT,

            fim_execucao TEXT,

            registros_extraidos INTEGER,

            registros_inseridos INTEGER,

            status TEXT,

            erro TEXT
        )
        """)

        conn.commit()

            # ==================================================
    # CATÁLOGO
    # ==================================================

    def update_catalog(
        self,
        conn,
        total_registros
    ):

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
            "CO_DANE_ICOCED",
            "CO",
            "co_icoced",
            "DANE",
            datetime.now().isoformat(),
            total_registros,
            "ATIVO"
        ))

        conn.commit()
    # ==================================================
    # CATÁLOGO
    # ==================================================

    def update_catalog(
        self,
        conn,
        total_registros
    ):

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
            "CO_DANE_ICOCED",
            "CO",
            "co_icoced",
            "DANE",
            datetime.now().isoformat(),
            total_registros,
            "ATIVO"
        ))

        conn.commit()
    # ==================================================
    # AUDITORIA
    # ==================================================

    def registrar_execucao(
        self,
        conn,
        inicio_execucao,
        fim_execucao,
        registros_extraidos,
        registros_inseridos,
        status,
        erro=None
    ):

        conn.execute("""
        INSERT INTO coletas_execucao (

            indicador_codigo,
            inicio_execucao,
            fim_execucao,
            registros_extraidos,
            registros_inseridos,
            status,
            erro

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            "CO_DANE_ICOCED",
            inicio_execucao,
            fim_execucao,
            registros_extraidos,
            registros_inseridos,
            status,
            erro
        ))

        conn.commit()

    # ==================================================
    # ANTI DUPLICIDADE
    # ==================================================

    def filter_existing(
        self,
        conn,
        df
    ):

        try:

            existentes = pd.read_sql(
                """
                SELECT
                    ano,
                    mes
                FROM co_icoced
                """,
                conn
            )

        except Exception:

            return df

        if existentes.empty:
            return df

        df = df.merge(
            existentes,
            on=["ano", "mes"],
            how="left",
            indicator=True
        )

        return (
            df[df["_merge"] == "left_only"]
            .drop(columns="_merge")
        )
    def save_sqlite(
        self,
        df
    ):

        self.DB_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        conn = sqlite3.connect(
            self.DB_FILE
        )

        self.ensure_database(conn)

        novos = self.filter_existing(
            conn,
            df
        )

        registros_extraidos = len(df)
        registros_inseridos = len(novos)

        logging.info(
            "Novos registros: %s",
            registros_inseridos
        )

        if not novos.empty:

            novos.to_sql(
                "co_icoced",
                conn,
                if_exists="append",
                index=False
            )

        self.update_catalog(
            conn,
            registros_extraidos
        )

        self.registrar_execucao(
            conn=conn,
            inicio_execucao=self.inicio_execucao,
            fim_execucao=datetime.now().isoformat(),
            registros_extraidos=registros_extraidos,
            registros_inseridos=registros_inseridos,
            status="SUCESSO"
        )

        conn.close()

    def export_csv(
        self,
        df
    ):

        self.CSV_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            self.CSV_FILE,
            sep=";",
            encoding="utf-8-sig",
            index=False
        )

    def run(self):

        self.inicio_execucao = (
            datetime.now().isoformat()
        )

        logging.info(
            "Iniciando coleta ICOCED"
        )

        df = self.extract()

        self.save_sqlite(df)

        self.export_csv(df)

        logging.info(
            "Processamento concluído"
        )


if __name__ == "__main__":
    DaneIcocedConnector().run()