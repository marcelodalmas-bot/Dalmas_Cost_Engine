"""
PE INEI IUPC Connector
"""

from pathlib import Path
import logging
import re

import requests


class CapecoConnector:

    ROOT_DIR = Path(__file__).resolve().parent.parent

    PDF_DIR = (
        ROOT_DIR
        / "data"
        / "raw"
        / "pdf"
    )

    IUPC_PAGE = (
        "https://www.gob.pe/en/institucion/inei/"
        "informes-publicaciones/"
        "4025211-indices-unificados-de-precios-de-la-construccion-para-las-trece-areas-geograficas"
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
            "nome": "INEI"
        }

    def discover_latest_pdf(self):

        logging.info(
            "Consultando página do INEI"
        )

        response = requests.get(
            self.IUPC_PAGE,
            timeout=60,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        matches = re.findall(
            r'https://cdn\.www\.gob\.pe/uploads/document/file/[^\s"]+\.pdf\?v=\d+',
            response.text,
            flags=re.IGNORECASE
        )

        if not matches:

            raise RuntimeError(
                "Nenhum PDF encontrado"
            )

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
            / "pe_inei_iupc_latest.pdf"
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

        self.download_latest_pdf()

        logging.info(
            "Conector finalizado"
        )


if __name__ == "__main__":

    CapecoConnector().run()