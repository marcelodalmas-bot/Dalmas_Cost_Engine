"""
DALMAS COST ENGINE
Guatemala IPMC Connector

Fonte: INE Guatemala
Indicador: IPMC
País: GT
"""

import time
from pathlib import Path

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

    FALLBACK_FILE = (
        ROOT_DIR
        / "data"
        / "raw"
        / "ipmc-septiembre-2026.xlsx"
    )

    MAX_RETRIES = 3

    CONNECT_TIMEOUT = 15
    READ_TIMEOUT = 30

    RETRY_DELAY = 5

    def download(self):

        self.XLSX_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        for tentativa in range(
            1,
            self.MAX_RETRIES + 1
        ):

            try:

                print(
                    f"Download Guatemala "
                    f"tentativa {tentativa}/"
                    f"{self.MAX_RETRIES}"
                )

                response = requests.get(
                    self.DOWNLOAD_URL,
                    timeout=(
                        self.CONNECT_TIMEOUT,
                        self.READ_TIMEOUT
                    )
                )

                response.raise_for_status()

                with open(
                    self.XLSX_FILE,
                    "wb"
                ) as arquivo:

                    arquivo.write(
                        response.content
                    )

                print(
                    "Download concluído:",
                    self.XLSX_FILE
                )

                return self.XLSX_FILE

            except requests.exceptions.RequestException as erro:

                print(
                    "Falha no download:",
                    erro
                )

                if tentativa < self.MAX_RETRIES:

                    time.sleep(
                        self.RETRY_DELAY
                    )

        print(
            "Download indisponível. "
            "Verificando fallback local."
        )

        if self.XLSX_FILE.exists():

            print(
                "Utilizando arquivo existente:",
                self.XLSX_FILE
            )

            return self.XLSX_FILE

        if self.FALLBACK_FILE.exists():

            print(
                "Utilizando fallback:",
                self.FALLBACK_FILE
            )

            return self.FALLBACK_FILE

        raise RuntimeError(
            "Falha no download IPMC Guatemala "
            "e nenhum arquivo local disponível."
        )

    def run(self):

        arquivo = self.download()

        print(
            "Arquivo IPMC disponível:",
            arquivo
        )

        return arquivo


if __name__ == "__main__":

    GuatemalaIPMCConnector().run()
