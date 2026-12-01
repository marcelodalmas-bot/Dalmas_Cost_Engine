"""
PE INEI IUPC Loader

Responsável por:

1. Ler CSV normalizado
2. Criar tabela SQLite
3. Inserir registros
4. Evitar duplicidades
"""

from pathlib import Path
import sqlite3

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = (
    ROOT_DIR
    / "data"
    / "raw"
    / "pe_inei_iupc_normalized.csv"
)

DB_FILE = (
    ROOT_DIR
    / "database"
    / "dalmas_cost_engine.db"
)


class CapecoLoader:

    TABLE_NAME = "pe_inei_iupc"

    def read_csv(self):

        if not CSV_FILE.exists():

            raise FileNotFoundError(
                f"CSV não encontrado: {CSV_FILE}"
            )

        return pd.read_csv(
            CSV_FILE
        )

    def create_table(
        self,
        conn
    ):

        conn.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {self.TABLE_NAME}
            (
                ano INTEGER NOT NULL,
                mes INTEGER NOT NULL,
                codigo TEXT NOT NULL,
                area_geografica INTEGER NOT NULL,
                indice REAL,
                data_coleta TEXT,

                PRIMARY KEY
                (
                    ano,
                    mes,
                    codigo,
                    area_geografica
                )
            )
            """
        )

        conn.commit()

    def load_dataframe(
        self,
        conn,
        df
    ):

        registros = 0

        for _, row in df.iterrows():

            conn.execute(
                f"""
                INSERT OR REPLACE INTO
                {self.TABLE_NAME}
                (
                    ano,
                    mes,
                    codigo,
                    area_geografica,
                    indice,
                    data_coleta
                )
                VALUES
                (
                    ?, ?, ?, ?, ?, ?
                )
                """,
                (
                    int(row["ano"]),
                    int(row["mes"]),
                    str(row["codigo"]),
                    int(row["area_geografica"]),
                    float(row["indice"]),
                    str(row["data_coleta"])
                )
            )

            registros += 1

        conn.commit()

        return registros

    def run(self):

        print(
            "\nLendo CSV..."
        )

        df = self.read_csv()

        print(
            "Registros CSV:",
            len(df)
        )

        DB_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        conn = sqlite3.connect(
            DB_FILE
        )

        try:

            self.create_table(
                conn
            )

            registros = (
                self.load_dataframe(
                    conn,
                    df
                )
            )

            print(
                "\nRegistros carregados:",
                registros
            )

            count = conn.execute(
                f"""
                SELECT COUNT(*)
                FROM {self.TABLE_NAME}
                """
            ).fetchone()[0]

            print(
                "Total na tabela:",
                count
            )

        finally:

            conn.close()


if __name__ == "__main__":

    CapecoLoader().run()