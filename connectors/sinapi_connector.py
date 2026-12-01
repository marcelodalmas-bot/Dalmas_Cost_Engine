"""
DALMAS COST ENGINE
SINAPI Connector

Fonte:
SIDRA / IBGE

Tabela:
2296

Indicador:
Custo médio m²
"""

from datetime import datetime
from pathlib import Path
import logging
import sqlite3

import pandas as pd
import requests


class SinapiConnector:

    TABLE_ID = 2296

    API_URL = (
        "https://apisidra.ibge.gov.br/values/"
        "t/2296"
        "/n1/1"
        "/p/last%2012"
    )

    MAIN_VARIABLE = (
        "Custo médio m² - moeda corrente"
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
        / "sinapi_custo_m2.csv"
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
    # DOWNLOAD
    # ==================================================

    def download(self):

        logging.info(
            "Coletando tabela SIDRA %s",
            self.TABLE_ID
        )

        response = requests.get(
            self.API_URL,
            timeout=60
        )

        response.raise_for_status()

        payload = response.json()

        if not isinstance(payload, list):
            raise TypeError(
                "Resposta SIDRA inválida"
            )

        if len(payload) < 2:
            raise ValueError(
                "Tabela sem dados"
            )

        metadata = payload[0]
        records = payload[1:]

        return metadata, records

    # ==================================================
    # NORMALIZAÇÃO
    # ==================================================

    def normalize(self):

        metadata, records = self.download()

        df = pd.DataFrame(records)

        logging.info(
            "Registros recebidos: %s",
            len(df)
        )

        df["valor"] = pd.to_numeric(
            df["V"]
            .astype(str)
            .str.replace(",", ".", regex=False),
            errors="coerce"
        )

        df["data_coleta"] = datetime.now()

        df = df.rename(
            columns={
                "NC": "nivel_territorial_codigo",
                "NN": "nivel_territorial_nome",
                "MC": "unidade_codigo",
                "MN": "unidade",
                "D1C": "territorio_codigo",
                "D1N": "territorio_nome",
                "D2C": "periodo_codigo",
                "D2N": "periodo",
                "D3C": "variavel_codigo",
                "D3N": "variavel_nome"
            }
        )

        return metadata, df

    # ==================================================
    # VARIÁVEL PRINCIPAL
    # ==================================================

    def get_main_indicator(self):

        metadata, df = self.normalize()

        df = df[
            df["variavel_nome"]
            == self.MAIN_VARIABLE
        ].copy()

        df = df.drop_duplicates(
            subset=[
                "periodo_codigo",
                "variavel_codigo"
            ],
            keep="last"
        )

        logging.info(
            "Registros da variável principal: %s",
            len(df)
        )

        return metadata, df

    # ==================================================
    # BANCO
    # ==================================================

    def ensure_database(
        self,
        conn
    ):

        conn.execute("""
        CREATE TABLE IF NOT EXISTS sinapi_2296 (

            nivel_territorial_codigo TEXT,
            nivel_territorial_nome TEXT,

            unidade_codigo TEXT,
            unidade TEXT,

            territorio_codigo TEXT,
            territorio_nome TEXT,

            periodo_codigo TEXT,
            periodo TEXT,

            variavel_codigo TEXT,
            variavel_nome TEXT,

            valor REAL,

            data_coleta DATETIME
        )
        """)

        conn.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_sinapi_2296
        ON sinapi_2296 (
            periodo_codigo,
            variavel_codigo
        )
        """)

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
            "BR_SINAPI_CUSTO_M2",
            "BR",
            "sinapi_2296",
            "SIDRA/IBGE",
            datetime.now(),
            total_registros,
            "ATIVO"
        ))

        conn.commit()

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
            "BR_SINAPI_CUSTO_M2",

            inicio_execucao,
            fim_execucao,

            registros_extraidos,
            registros_inseridos,

            status,
            erro
        ))

        conn.commit()

    def filter_existing(
        self,
        conn,
        df
    ):

        try:

            existentes = pd.read_sql(
                """
                SELECT
                    periodo_codigo,
                    variavel_codigo
                FROM sinapi_2296
                """,
                conn
            )

        except Exception:

            return df

        if existentes.empty:
            return df

        df = df.merge(
            existentes,
            on=[
                "periodo_codigo",
                "variavel_codigo"
            ],
            how="left",
            indicator=True
        )

        return (
            df[df["_merge"] == "left_only"]
            .drop(columns="_merge")
        )

    def save_sqlite(
        self,
        metadata,
        df
    ):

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

        if not novos.empty:

            novos.to_sql(
                "sinapi_2296",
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
            fim_execucao=datetime.now(),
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

        self.inicio_execucao = datetime.now()

        logging.info(
            "Iniciando coleta SINAPI"
        )

        metadata, df = (
            self.get_main_indicator()
        )

        self.save_sqlite(
            metadata,
            df
        )

        self.export_csv(df)

        logging.info(
            "Processamento concluído"
        )


if __name__ == "__main__":
    SinapiConnector().run()