"""
PE INEI IUPC Parser
Converte o PDF baixado pelo connector
em DataFrame normalizado.
"""

from pathlib import Path
from datetime import datetime
import re

import pandas as pd
from pypdf import PdfReader


ROOT_DIR = Path(__file__).resolve().parent.parent

PDF_FILE = (
    ROOT_DIR
    / "data"
    / "raw"
    / "pdf"
    / "pe_inei_iupc_latest.pdf"
)

CSV_FILE = (
    ROOT_DIR
    / "data"
    / "raw"
    / "pe_inei_iupc_normalized.csv"
)


class CapecoParser:

    def read_pdf(self):

        if not PDF_FILE.exists():

            raise FileNotFoundError(
                f"PDF não encontrado: {PDF_FILE}"
            )

        reader = PdfReader(
            str(PDF_FILE)
        )

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text
                text += "\n"

        return text

    def detect_reference_period(
        self,
        text
    ):

        meses = {
            "enero": 1,
            "febrero": 2,
            "marzo": 3,
            "abril": 4,
            "mayo": 5,
            "junio": 6,
            "julio": 7,
            "agosto": 8,
            "septiembre": 9,
            "octubre": 10,
            "noviembre": 11,
            "diciembre": 12
        }

        match = re.search(
            r"mes de ([a-z]+) de (\d{4})",
            text,
            flags=re.IGNORECASE
        )

        if not match:

            return (
                datetime.now().year,
                datetime.now().month
            )

        mes_nome = (
            match.group(1)
            .lower()
        )

        ano = int(
            match.group(2)
        )

        mes = meses.get(
            mes_nome,
            datetime.now().month
        )

        return (
            ano,
            mes
        )

    def parse_table(
        self,
        text
    ):

        ano, mes = (
            self.detect_reference_period(
                text
            )
        )

        registros = []

        linhas = text.splitlines()

        for linha in linhas:

            linha = (
                linha
                .replace(",", ".")
                .replace("**", " ")
                .strip()
            )

            match = re.match(
                r"^(\d{2}(?:-\d+)?)\s+(.*)$",
                linha
            )

            if not match:

                continue

            codigo = (
                match.group(1)
                .strip()
            )

            valores = re.findall(
                r"\d+\.\d+",
                match.group(2)
            )

            if len(valores) < 13:

                continue

            for area in range(
                1,
                14
            ):

                try:

                    indice = float(
                        valores[area - 1]
                    )

                except Exception:

                    continue

                registros.append(
                    {
                        "ano": ano,
                        "mes": mes,
                        "codigo": codigo,
                        "area_geografica": area,
                        "indice": indice,
                        "data_coleta": (
                            datetime
                            .now()
                            .isoformat()
                        )
                    }
                )

        return pd.DataFrame(
            registros
        )

    def save_csv(
        self,
        df
    ):

        df.to_csv(
            CSV_FILE,
            index=False,
            encoding="utf-8-sig"
        )

        return CSV_FILE

    def run(self):

        print(
            "\nLendo PDF..."
        )

        text = self.read_pdf()

        print(
            "Texto extraído:",
            len(text)
        )

        df = self.parse_table(
            text
        )

        print(
            "\nRegistros:",
            len(df)
        )

        print(
            "\nPrimeiras linhas:\n"
        )

        print(
            df.head()
        )

        csv_file = (
            self.save_csv(df)
        )

        print(
            "\nCSV salvo:"
        )

        print(
            csv_file
        )


if __name__ == "__main__":

    CapecoParser().run()