"""Testes offline do download atomico IPMC Guatemala.
Requer conector com validate_xlsx, stream=True e os.replace.
"""
import io
import os
from unittest.mock import Mock

import pytest
import requests
from openpyxl import Workbook

from connectors import gt_ipmc_connector as module


HEADERS = [
    "AÑO", "MES", "GRUPO", "SECCIÓN", "SUBSECCIÓN",
    "CÓDIGO ARTÍCULO", "NOMBRE ARTÍCULO", "UNIDAD DE MEDIDA", "ÍNDICE",
]


def xlsx_bytes(valid=True):
    wb = Workbook()
    ws = wb.active
    ws.append(HEADERS if valid else ["OUTRA", "COLUNA"])
    ws.append([2026, "Septiembre", "A", 1, None, 1, "Material teste", "unidad", 142.05] if valid else [1, 2])
    buffer = io.BytesIO()
    wb.save(buffer)
    wb.close()
    return buffer.getvalue()


class FakeResponse:
    def __init__(self, payload, error=None):
        self.payload = payload
        self.error = error

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def raise_for_status(self):
        return None

    def iter_content(self, chunk_size):
        if self.error:
            yield self.payload[:20]
            raise self.error
        for offset in range(0, len(self.payload), chunk_size):
            yield self.payload[offset:offset + chunk_size]


@pytest.fixture
def connector(tmp_path, monkeypatch):
    c = module.GuatemalaIPMCConnector()
    c.XLSX_FILE = tmp_path / "gt_ipmc_latest.xlsx"
    c.FALLBACK_FILE = tmp_path / "ipmc-septiembre-2026.xlsx"
    c.MAX_RETRIES = 2
    c.RETRY_DELAY = 0
    monkeypatch.setattr(module.time, "sleep", lambda _: None)
    return c


def set_response(monkeypatch, response):
    monkeypatch.setattr(module.requests, "get", lambda *args, **kwargs: response)


def assert_no_temp_files(connector):
    assert not list(connector.XLSX_FILE.parent.glob(".gt_ipmc_*.xlsx"))


def test_xlsx_valido_substitui_atomico(connector, monkeypatch):
    antigo = xlsx_bytes()
    novo = xlsx_bytes()
    connector.XLSX_FILE.write_bytes(antigo)
    set_response(monkeypatch, FakeResponse(novo))
    original_replace = module.os.replace
    calls = []

    def spy_replace(source, destination):
        calls.append((source, destination))
        assert connector.XLSX_FILE.read_bytes() == antigo
        return original_replace(source, destination)

    monkeypatch.setattr(module.os, "replace", spy_replace)
    assert connector.download() == connector.XLSX_FILE
    assert connector.XLSX_FILE.read_bytes() == novo
    assert len(calls) == 1
    assert_no_temp_files(connector)


def test_html_nao_substitui_arquivo_valido(connector, monkeypatch):
    original = xlsx_bytes()
    connector.XLSX_FILE.write_bytes(original)
    set_response(monkeypatch, FakeResponse(b"<html>erro</html>"))
    assert connector.download() == connector.XLSX_FILE
    assert connector.XLSX_FILE.read_bytes() == original
    assert_no_temp_files(connector)


def test_xlsx_com_colunas_erradas_nao_substitui(connector, monkeypatch):
    original = xlsx_bytes()
    connector.XLSX_FILE.write_bytes(original)
    set_response(monkeypatch, FakeResponse(xlsx_bytes(valid=False)))
    assert connector.download() == connector.XLSX_FILE
    assert connector.XLSX_FILE.read_bytes() == original
    assert_no_temp_files(connector)


def test_download_interrompido_preserva_original(connector, monkeypatch):
    original = xlsx_bytes()
    connector.XLSX_FILE.write_bytes(original)
    set_response(monkeypatch, FakeResponse(xlsx_bytes(), requests.exceptions.ReadTimeout("falha simulada")))
    assert connector.download() == connector.XLSX_FILE
    assert connector.XLSX_FILE.read_bytes() == original
    assert_no_temp_files(connector)


def test_fallback_secundario_valido(connector, monkeypatch):
    fallback = xlsx_bytes()
    connector.FALLBACK_FILE.write_bytes(fallback)
    set_response(monkeypatch, FakeResponse(b"nao e xlsx"))
    assert connector.download() == connector.FALLBACK_FILE
    assert connector.FALLBACK_FILE.read_bytes() == fallback
    assert not connector.XLSX_FILE.exists()
    assert_no_temp_files(connector)


def test_sem_fallback_valido_gera_erro(connector, monkeypatch):
    connector.FALLBACK_FILE.write_bytes(b"corrompido")
    set_response(monkeypatch, FakeResponse(b"invalido"))
    with pytest.raises(RuntimeError, match="nenhum XLSX local valido"):
        connector.download()
    assert not connector.XLSX_FILE.exists()
    assert_no_temp_files(connector)
