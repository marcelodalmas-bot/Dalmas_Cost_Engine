"""Testes offline de timeout, retries e fallback do IPMC Guatemala.
Compatíveis com download em stream e validação XLSX antes de os.replace().
"""

from io import BytesIO

import pytest
import requests
from openpyxl import Workbook

from connectors import gt_ipmc_connector as module


HEADERS = [
    "AÑO", "MES", "GRUPO", "SECCIÓN", "SUBSECCIÓN",
    "CÓDIGO ARTÍCULO", "NOMBRE ARTÍCULO", "UNIDAD DE MEDIDA", "ÍNDICE",
]


def xlsx_valido():
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(HEADERS)
    sheet.append([2026, "Septiembre", "A", 1, None, 1, "Material teste", "unidad", 142.05])
    buffer = BytesIO()
    workbook.save(buffer)
    workbook.close()
    return buffer.getvalue()


class RespostaSimulada:
    def __init__(self, conteudo=b"", erro_http=None):
        self.conteudo = conteudo
        self.erro_http = erro_http

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def raise_for_status(self):
        if self.erro_http:
            raise self.erro_http

    def iter_content(self, chunk_size):
        for inicio in range(0, len(self.conteudo), chunk_size):
            yield self.conteudo[inicio:inicio + chunk_size]


@pytest.fixture
def connector(tmp_path, monkeypatch):
    instancia = module.GuatemalaIPMCConnector()
    instancia.XLSX_FILE = tmp_path / "gt_ipmc_latest.xlsx"
    instancia.FALLBACK_FILE = tmp_path / "ipmc-septiembre-2026.xlsx"
    instancia.MAX_RETRIES = 3
    instancia.CONNECT_TIMEOUT = 15
    instancia.READ_TIMEOUT = 30
    instancia.RETRY_DELAY = 0
    monkeypatch.setattr(module.time, "sleep", lambda _: None)
    return instancia


def test_timeout_tres_tentativas(connector, monkeypatch):
    chamadas = []

    def timeout(*args, **kwargs):
        chamadas.append(1)
        raise requests.exceptions.Timeout("Timeout simulado")

    monkeypatch.setattr(module.requests, "get", timeout)
    with pytest.raises(RuntimeError, match="nenhum XLSX local valido"):
        connector.download()
    assert len(chamadas) == 3
    assert not connector.XLSX_FILE.exists()


def test_timeout_configurado(connector, monkeypatch):
    parametros = []

    def request(*args, **kwargs):
        parametros.append(kwargs)
        return RespostaSimulada(xlsx_valido())

    monkeypatch.setattr(module.requests, "get", request)
    assert connector.download() == connector.XLSX_FILE
    assert parametros[0]["timeout"] == (15, 30)
    assert parametros[0]["stream"] is True
    module.GuatemalaIPMCConnector.validate_xlsx(connector.XLSX_FILE)


def test_recuperacao_apos_timeout(connector, monkeypatch):
    chamadas = []

    def request(*args, **kwargs):
        chamadas.append(1)
        if len(chamadas) == 1:
            raise requests.exceptions.Timeout("Primeira tentativa")
        return RespostaSimulada(xlsx_valido())

    monkeypatch.setattr(module.requests, "get", request)
    assert connector.download() == connector.XLSX_FILE
    assert len(chamadas) == 2
    connector.validate_xlsx(connector.XLSX_FILE)


def test_fallback_arquivo_principal(connector, monkeypatch):
    conteudo = xlsx_valido()
    connector.XLSX_FILE.write_bytes(conteudo)

    def offline(*args, **kwargs):
        raise requests.exceptions.ConnectionError("Sem conexão")

    monkeypatch.setattr(module.requests, "get", offline)
    assert connector.download() == connector.XLSX_FILE
    assert connector.XLSX_FILE.read_bytes() == conteudo


def test_fallback_arquivo_secundario(connector, monkeypatch):
    conteudo = xlsx_valido()
    connector.FALLBACK_FILE.write_bytes(conteudo)

    def offline(*args, **kwargs):
        raise requests.exceptions.ConnectionError("Sem conexão")

    monkeypatch.setattr(module.requests, "get", offline)
    assert connector.download() == connector.FALLBACK_FILE
    assert connector.FALLBACK_FILE.read_bytes() == conteudo
    assert not connector.XLSX_FILE.exists()


def test_erro_http_com_fallback(connector, monkeypatch):
    conteudo = xlsx_valido()
    connector.XLSX_FILE.write_bytes(conteudo)
    monkeypatch.setattr(
        module.requests, "get",
        lambda *args, **kwargs: RespostaSimulada(
            erro_http=requests.exceptions.HTTPError("HTTP 503")
        ),
    )
    assert connector.download() == connector.XLSX_FILE
    assert connector.XLSX_FILE.read_bytes() == conteudo


def test_sem_rede_sem_fallback(connector, monkeypatch):
    chamadas = []

    def offline(*args, **kwargs):
        chamadas.append(1)
        raise requests.exceptions.ConnectionError("Sem conexão")

    monkeypatch.setattr(module.requests, "get", offline)
    with pytest.raises(RuntimeError, match="nenhum XLSX local valido"):
        connector.download()
    assert len(chamadas) == 3
    assert not connector.XLSX_FILE.exists()


def test_sucesso_primeira_tentativa(connector, monkeypatch):
    chamadas = []

    def request(*args, **kwargs):
        chamadas.append(1)
        return RespostaSimulada(xlsx_valido())

    monkeypatch.setattr(module.requests, "get", request)
    assert connector.download() == connector.XLSX_FILE
    assert len(chamadas) == 1
    connector.validate_xlsx(connector.XLSX_FILE)
