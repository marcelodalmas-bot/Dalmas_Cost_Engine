"""DALMAS COST ENGINE - Guatemala IPMC: download atomico e validacao XLSX."""

import os
import tempfile
import time
import zipfile
from pathlib import Path

import requests
from openpyxl import load_workbook


class GuatemalaIPMCConnector:
    ROOT_DIR = Path(__file__).resolve().parent.parent
    DOWNLOAD_URL = (
        "https://datos.ine.gob.gt/"
        "dataset/b45673c0-6227-4469-ad7a-c956392fd058/"
        "resource/7a374e7a-5635-4785-a6e0-3384ddb5cc24/"
        "download/ipmc-septiembre-2026.xlsx"
    )
    XLSX_FILE = ROOT_DIR / "data" / "raw" / "gt_ipmc_latest.xlsx"
    FALLBACK_FILE = ROOT_DIR / "data" / "raw" / "ipmc-septiembre-2026.xlsx"
    MAX_RETRIES = 3
    CONNECT_TIMEOUT = 15
    READ_TIMEOUT = 30
    RETRY_DELAY = 5
    CHUNK_SIZE = 64 * 1024
    REQUIRED_COLUMNS = {
        "AÑO", "MES", "GRUPO", "SECCIÓN", "SUBSECCIÓN",
        "CÓDIGO ARTÍCULO", "NOMBRE ARTÍCULO", "UNIDAD DE MEDIDA", "ÍNDICE",
    }

    @classmethod
    def validate_xlsx(cls, path):
        """Valida container ZIP, cabecalho e ao menos um registro IPMC."""
        path = Path(path)
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError("Arquivo XLSX vazio ou ausente")
        if not zipfile.is_zipfile(path):
            raise ValueError("Conteudo recebido nao e um XLSX (ZIP invalido)")
        with zipfile.ZipFile(path) as archive:
            if archive.testzip() is not None:
                raise ValueError("XLSX corrompido")
        workbook = load_workbook(path, read_only=True, data_only=True)
        try:
            for sheet in workbook.worksheets:
                rows = sheet.iter_rows(values_only=True)
                header = next(rows, None)
                if header is None:
                    continue
                columns = {str(v).strip() for v in header if v is not None}
                if not cls.REQUIRED_COLUMNS.issubset(columns):
                    continue
                if not any(
                    row and any(v is not None for v in row)
                    for row in rows
                ):
                    raise ValueError("Planilha IPMC sem registros")
                return path
            raise ValueError("Colunas obrigatorias IPMC nao encontradas")
        finally:
            workbook.close()

    def download(self):
        self.XLSX_FILE.parent.mkdir(parents=True, exist_ok=True)
        attempts = max(1, int(self.MAX_RETRIES))
        for attempt in range(1, attempts + 1):
            temp_path = None
            try:
                print(f"Guatemala IPMC: tentativa {attempt}/{attempts}", flush=True)
                # O temporario fica na mesma pasta para os.replace ser atomico.
                with tempfile.NamedTemporaryFile(
                    mode="wb", suffix=".xlsx", prefix=".gt_ipmc_",
                    dir=self.XLSX_FILE.parent, delete=False
                ) as temporary:
                    temp_path = Path(temporary.name)
                    with requests.get(
                        self.DOWNLOAD_URL,
                        timeout=(self.CONNECT_TIMEOUT, self.READ_TIMEOUT),
                        stream=True,
                    ) as response:
                        response.raise_for_status()
                        for chunk in response.iter_content(chunk_size=self.CHUNK_SIZE):
                            if chunk:
                                temporary.write(chunk)
                self.validate_xlsx(temp_path)
                os.replace(temp_path, self.XLSX_FILE)
                temp_path = None
                print(f"XLSX validado e salvo: {self.XLSX_FILE}", flush=True)
                return self.XLSX_FILE
            except (requests.exceptions.RequestException, OSError, ValueError,
                    zipfile.BadZipFile) as error:
                print(f"Falha na tentativa {attempt}: {error}", flush=True)
                if attempt < attempts:
                    time.sleep(self.RETRY_DELAY)
            finally:
                if temp_path is not None:
                    temp_path.unlink(missing_ok=True)

        for candidate in (self.XLSX_FILE, self.FALLBACK_FILE):
            if candidate.is_file():
                try:
                    self.validate_xlsx(candidate)
                except (OSError, ValueError, zipfile.BadZipFile) as error:
                    print(f"Fallback invalido {candidate.name}: {error}", flush=True)
                    continue
                print(f"Usando XLSX local validado: {candidate}", flush=True)
                return candidate
        raise RuntimeError("Falha no download IPMC Guatemala e nenhum XLSX local valido")

    def run(self):
        path = self.download()
        print(f"Arquivo IPMC disponivel: {path}")
        return path


if __name__ == "__main__":
    GuatemalaIPMCConnector().run()
