import json
import re
from pathlib import Path

from pypdf import PdfReader


class PEIUPCParser:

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
                print(exc)

        return "\n".join(pages)

    def extract_period(self, text):

        match = re.search(
            r"mes de octubre de (\d{4})",
            text,
            re.IGNORECASE
        )

        if match:
            return int(match.group(1)), 10

        return None, None

    def parse_table(self, text):

        indices = {}

        pattern = re.compile(
            r"(\d{2}(?:-\d)?)\*+\s+(.+?)(?=\s+\d{2}(?:-\d)?\*+|\(\*\) Sin índice|Artículo 2)",
            re.DOTALL
        )

        matches = pattern.findall(text)

        for codigo, bloco in matches:

            numeros = re.findall(
                r"\d+,\d+",
                bloco
            )

            if len(numeros) >= 13:

                areas = {}

                for i in range(13):

                    areas[str(i + 1)] = float(
                        numeros[i].replace(",", ".")
                    )

                indices[codigo] = areas

        return indices

    def build_metadata(self):

        text = self.extract_text()

        ano, mes = self.extract_period(text)

        indices = self.parse_table(text)

        return {
            "pais": "PE",
            "fonte": "INEI",
            "indice": "IUPC",
            "ano": ano,
            "mes": mes,
            "base": "2025-12",
            "indices": indices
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

        print(f"JSON salvo em: {output_file}")


if __name__ == "__main__":

    ROOT = Path(__file__).resolve().parent.parent

    pdf_path = (
        ROOT /
        "data" /
        "raw" /
        "pdf" /
        "pe_iupc_latest.pdf"
    )

    parser = PEIUPCParser(pdf_path)

    resultado = parser.build_metadata()

    print(
        json.dumps(
            resultado,
            ensure_ascii=False,
            indent=2
        )
    )

    parser.save_json(
        ROOT /
        "data" /
        "processed" /
        "pe_iupc.json"
    )