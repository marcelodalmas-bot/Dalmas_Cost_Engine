"""
PE INEI IUPC Connector
"""

from pathlib import Path
import logging


class CapecoConnector:

    ROOT_DIR = Path(__file__).resolve().parent.parent

    PDF_DIR = (
        ROOT_DIR
        / "data"
        / "raw"
        / "pdf"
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
            "Conector finalizado"
        )


if __name__ == "__main__":

    CapecoConnector().run()