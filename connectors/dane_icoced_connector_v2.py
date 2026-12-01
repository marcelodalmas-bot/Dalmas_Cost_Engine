from datetime import datetime
from pathlib import Path
import logging

import pandas as pd


class CoIcocedConnector:

    ROOT_DIR = Path(__file__).resolve().parent.parent

    XLSX_FILE = (
        ROOT_DIR
        / "data"
        / "raw"
        / "co_icoced.xlsx"
    )

    CSV_FILE = (
        ROOT_DIR
        / "data"
        / "processed"
        / "co_icoced.csv"
    )

    JSON_FILE = (
        ROOT_DIR
        / "data"
        / "processed"
        / "co_icoced.json"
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

    def detect_sheet(self):

        excel = pd.ExcelFile(
            self.XLSX_FILE,
            engine="openpyxl"
        )

        logging.info(
            "Abas encontradas: %s",
            excel.sheet_names
        )

        for aba in excel.sheet_names:

            try:

                teste = pd.read_excel(
                    excel,
                    sheet_name=aba,
                    header=None,
                    nrows=30
                )

                texto = " ".join(
                    teste.fillna("")
                    .astype(str)
                    .values
                    .flatten()
                ).lower()

                palavras = [
                    "índice",
                    "indice",
                    "variacion",
                    "variación",
                    "mensual",
                    "anual"
                ]

                if any(
                    palavra in texto
                    for palavra in palavras
                ):

                    logging.info(
                        "Aba detectada: %s",
                        aba
                    )

                    return aba

            except Exception:
                pass

        logging.warning(
            "Nenhuma aba identificada. "
            "Usando a primeira."
        )

        return excel.sheet_names[0]

    def extract(self):

        if not self.XLSX_FILE.exists():

            raise FileNotFoundError(
                f"Arquivo não encontrado: "
                f"{self.XLSX_FILE}"
            )

        aba = self.detect_sheet()

        df = pd.read_excel(
            self.XLSX_FILE,
            sheet_name=aba,
            header=None,
            engine="openpyxl"
        )

        logging.info(
            "Planilha carregada: %s linhas x %s colunas",
            df.shape[0],
            df.shape[1]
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

        df["ano"] = (
            df["ano"]
            .ffill()
        )

        df["ano"] = pd.to_numeric(
            df["ano"],
            errors="coerce"
        )

        for coluna in [
            "indice",
            "variacao_mensal",
            "variacao_ano",
            "variacao_anual"
        ]:

            df[coluna] = pd.to_numeric(
                df[coluna],
                errors="coerce"
            )

        df = df.dropna(
            subset=[
                "ano",
                "mes"
            ]
        )

        df["data_coleta"] = (
            datetime.now().isoformat()
        )

        return df

    def save_csv(self, df):

        self.CSV_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            self.CSV_FILE,
            sep=";",
            index=False,
            encoding="utf-8-sig"
        )

        logging.info(
            "CSV salvo: %s",
            self.CSV_FILE
        )

    def save_json(self, df):

        registros = []

        for _, row in df.iterrows():

            registros.append({
                "ano": int(row["ano"]),
                "mes": str(row["mes"]),
                "indice": row["indice"],
                "variacao_mensal": row["variacao_mensal"],
                "variacao_ano": row["variacao_ano"],
                "variacao_anual": row["variacao_anual"],
                "data_coleta": row["data_coleta"]
            })

        self.JSON_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        import json

        with open(
            self.JSON_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                registros,
                f,
                ensure_ascii=False,
                indent=4
            )

        logging.info(
            "JSON salvo: %s",
            self.JSON_FILE
        )

    def run(self):

        df = self.extract()

        logging.info(
            "Registros encontrados: %s",
            len(df)
        )

        print(df.head())

        self.save_csv(df)
        self.save_json(df)


if __name__ == "__main__":

    CoIcocedConnector().run()