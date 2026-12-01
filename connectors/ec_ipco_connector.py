"""
EC INEC IPCO Connector

Baixa o boletim mais recente do
Índice de Precios de la Construcción (IPCO)
do INEC Ecuador.
"""

from pathlib import Path
import logging
import re

import requests


class IPCOConnector:

    ROOT_DIR = Path(__file__).resolve().parent.parent

    PDF_DIR = (
        ROOT_DIR
        / "data"
        / "raw"
        / "pdf"
    )

    IPCO_PAGE = (
        "https://www.ecuadorencifras.gob.ec/"
        "indice-de-precios-de-la-construccion/"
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

    def discover_source(self):

        return {
            "nome": "INEC Ecuador",
            "indicador": "IPCO"
        }

    def discover_latest_pdf(self):

        logging.info(
            "Consultando página IPCO"
        )

        response = requests.get(
            self.IPCO_PAGE,
            timeout=60,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        matches = re.findall(
            r'https://www\.ecuadorencifras\.gob\.ec/[^"]+\.pdf',
            response.text,
            flags=re.IGNORECASE
        )

        if not matches:

            raise RuntimeError(
                "Nenhum PDF IPCO encontrado"
            )

        boletins = [
            url
            for url in matches
            if "IPCO" in url.upper()
        ]

        if boletins:

            pdf_url = boletins[0]

        else:

            pdf_url = matches[0]

        logging.info(
            "PDF encontrado:"
        )

        logging.info(
            pdf_url
        )

        return pdf_url

    def download_latest_pdf(self):

        pdf_url = self.discover_latest_pdf()

        self.PDF_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        pdf_file = (
            self.PDF_DIR
            / "ec_ipco_latest.pdf"
        )

        logging.info(
            "Baixando PDF"
        )

        response = requests.get(
            pdf_url,
            timeout=120,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        with open(
            pdf_file,
            "wb"
        ) as file:

            file.write(
                response.content
            )

        logging.info(
            "PDF salvo em: %s",
            pdf_file
        )

        return pdf_file

    def run(self):

        logging.info(
            "Conector iniciado"
        )

        source = self.discover_source()

        logging.info(
            "Fonte: %s",
            source["nome"]
        )

        logging.info(
            "Indicador: %s",
            source["indicador"]
        )

        self.download_latest_pdf()

        logging.info(
            "Conector finalizado"
        )


if __name__ == "__main__":

    IPCOConnector().run()