import json
import re

from datetime import datetime
from pathlib import Path

from pypdf import PdfReader


MESES_ES = {
    "ENE": 1,
    "FEB": 2,
    "MAR": 3,
    "ABR": 4,
    "MAY": 5,
    "JUN": 6,
    "JUL": 7,
    "AGO": 8,
    "SEP": 9,
    "OCT": 10,
    "NOV": 11,
    "DIC": 12,
}


class IPCOParser:

    def __init__(self, pdf_file):
        self.pdf_file = Path(pdf_file)

    def extract_text(self):

        if not self.pdf_file.exists():
            raise FileNotFoundError(
                f"PDF não encontrado: {self.pdf_file}"
            )

        reader = PdfReader(str(self.pdf_file))

        pages = []

        for page in reader.pages:

            try:

                text = page.extract_text()

                if text:
                    pages.append(text)

            except Exception as exc:

                print(
                    f"Erro ao ler página: {exc}"
                )

        return "\n".join(pages)

    def extract_period(self, text):

        matches = re.findall(
            r"(ENE|FEB|MAR|ABR|MAY|JUN|JUL|AGO|SEP|OCT|NOV|DIC)/(\d{2})",
            text
        )

        if not matches:
            return None, None

        mes_txt, ano_txt = matches[-1]

        return (
            2000 + int(ano_txt),
            MESES_ES[mes_txt]
        )

    def extract_general_index(self, text):

        inicio = text.find(
            "Índice General de la Construcción"
        )

        fim = text.find(
            "Índice General al Consumidor"
        )

        if inicio == -1 or fim == -1:
            return None

        trecho = text[inicio:fim]

        valores = re.findall(
            r"\d+,\d+",
            trecho
        )

        if not valores:
            return None

        return float(
            valores[-1]
            .replace(",", ".")
        )

    def build_metadata(self):

        text = self.extract_text()

        ano, mes = self.extract_period(
            text
        )

        indice_geral = (
            self.extract_general_index(
                text
            )
        )

        return {
            "pais": "EC",
            "fonte": "INEC",
            "indice": "IPCO",

            "ano": ano,
            "mes": mes,

            "indice_geral": indice_geral,

            "variacao_mensal": None,
            "variacao_ano": None,
            "variacao_anual": None,

            "data_referencia":
                f"{ano}-{mes:02d}",

            "data_coleta":
                datetime.now().isoformat(),

            "metadados": {}
        }

    def save_json(self, output_file):

        output_file = Path(output_file)

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        data = self.build_metadata()

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )

        print(
            f"JSON salvo em: {output_file}"
        )

        return output_file


if __name__ == "__main__":

    ROOT = (
        Path(__file__)
        .resolve()
        .parent
        .parent
    )

    pdf_path = (
        ROOT
        / "data"
        / "raw"
        / "pdf"
        / "ec_ipco_latest.pdf"
    )

    parser = IPCOParser(
        pdf_path
    )

    resultado = (
        parser.build_metadata()
    )

    print(
        json.dumps(
            resultado,
            ensure_ascii=False,
            indent=4
        )
    )

    output_file = (
        ROOT
        / "data"
        / "processed"
        / f"ec_ipco_{resultado['ano']}_{resultado['mes']:02d}.json"
    )

    parser.save_json(
        output_file
    )