"""
DALMAS COST ENGINE

Guatemala IPMC Connector

Fonte:
INE Guatemala

Indicador:
IPMC

País:
GT
"""

from pathlib import Path
from datetime import datetime

import requests


class GuatemalaIPMCConnector:

    ROOT_DIR = Path(__file__).resolve().parent.parent

    DOWNLOAD_URL = (
        "https://datos.ine.gob.gt/"
        "dataset/b45673c0-6227-4469-ad7a-c956392fd058/"
        "resource/7a374e7a-5635-4785-a6e0-3384ddb5cc24/"
        "download/ipmc-septiembre-2026.xlsx"
    )

    XLSX_FILE = (
        ROOT_DIR
        / "data"
        / "raw"
        / "gt_ipmc_latest.xlsx"
    )

    def download(self):

        self.XLSX_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        response = requests.get(
            self.DOWNLOAD_URL,
            timeout=120
        )

        response.raise_for_status()

        with open(
            self.XLSX_FILE,
            "wb"
        ) as f:

            f.write(
                response.content
            )

        return self.XLSX_FILE

    def run(self):

        arquivo = self.download()

        print(
            f"Arquivo salvo: {arquivo}"
        )

        return arquivo


if __name__ == "__main__":

    GuatemalaIPMCConnector().run()