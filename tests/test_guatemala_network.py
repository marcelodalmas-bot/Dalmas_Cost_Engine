"""
DALMAS COST ENGINE
Testes offline do conector IPMC Guatemala.

Não acessa a internet.
Não modifica os arquivos reais do projeto.
"""

from unittest.mock import Mock

import pytest
import requests

from connectors.gt_ipmc_connector import GuatemalaIPMCConnector


@pytest.fixture
def connector(tmp_path, monkeypatch):
    """Conector isolado em diretório temporário."""

    instancia = GuatemalaIPMCConnector()

    instancia.XLSX_FILE = (
        tmp_path / "gt_ipmc_latest.xlsx"
    )

    instancia.FALLBACK_FILE = (
        tmp_path / "ipmc-septiembre-2026.xlsx"
    )

    instancia.MAX_RETRIES = 3
    instancia.CONNECT_TIMEOUT = 15
    instancia.READ_TIMEOUT = 30
    instancia.RETRY_DELAY = 0

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.time.sleep",
        lambda _: None,
    )

    return instancia


def test_timeout_tres_tentativas(connector, monkeypatch):
    """Confirma três tentativas após timeout."""

    chamadas = []

    def simular_timeout(*args, **kwargs):
        chamadas.append(1)
        raise requests.exceptions.Timeout(
            "Timeout simulado"
        )

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        simular_timeout,
    )

    with pytest.raises(
        RuntimeError,
        match="nenhum arquivo local",
    ):
        connector.download()

    assert len(chamadas) == 3


def test_timeout_configurado(connector, monkeypatch):
    """Confirma os parâmetros de timeout."""

    parametros = []

    resposta = Mock()
    resposta.content = b"arquivo simulado"
    resposta.raise_for_status.return_value = None

    def simular_requisicao(*args, **kwargs):
        parametros.append(kwargs)
        return resposta

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        simular_requisicao,
    )

    connector.download()

    assert parametros[0]["timeout"] == (15, 30)


def test_recuperacao_apos_timeout(connector, monkeypatch):
    """Primeira tentativa falha; segunda funciona."""

    chamadas = []

    resposta = Mock()
    resposta.content = b"arquivo recuperado"
    resposta.raise_for_status.return_value = None

    def simular_requisicao(*args, **kwargs):
        chamadas.append(1)

        if len(chamadas) == 1:
            raise requests.exceptions.Timeout(
                "Timeout inicial"
            )

        return resposta

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        simular_requisicao,
    )

    resultado = connector.download()

    assert len(chamadas) == 2
    assert resultado == connector.XLSX_FILE
    assert (
        connector.XLSX_FILE.read_bytes()
        == b"arquivo recuperado"
    )


def test_fallback_arquivo_principal(connector, monkeypatch):
    """Preserva o arquivo principal quando a rede falha."""

    connector.XLSX_FILE.write_bytes(
        b"arquivo existente"
    )

    def falha_rede(*args, **kwargs):
        raise requests.exceptions.ConnectionError(
            "Servidor indisponivel"
        )

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        falha_rede,
    )

    resultado = connector.download()

    assert resultado == connector.XLSX_FILE
    assert (
        connector.XLSX_FILE.read_bytes()
        == b"arquivo existente"
    )


def test_fallback_arquivo_secundario(connector, monkeypatch):
    """Utiliza o arquivo alternativo."""

    connector.FALLBACK_FILE.write_bytes(
        b"fallback local"
    )

    def falha_rede(*args, **kwargs):
        raise requests.exceptions.ConnectionError(
            "Falha simulada"
        )

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        falha_rede,
    )

    resultado = connector.download()

    assert resultado == connector.FALLBACK_FILE
    assert (
        connector.FALLBACK_FILE.read_bytes()
        == b"fallback local"
    )


def test_erro_http_com_fallback(connector, monkeypatch):
    """Erro HTTP 503 com recuperação local."""

    connector.XLSX_FILE.write_bytes(
        b"arquivo preservado"
    )

    resposta = Mock()
    resposta.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("HTTP 503")
    )

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        lambda *args, **kwargs: resposta,
    )

    resultado = connector.download()

    assert resultado == connector.XLSX_FILE
    assert (
        connector.XLSX_FILE.read_bytes()
        == b"arquivo preservado"
    )


def test_sem_rede_sem_fallback(connector, monkeypatch):
    """Falha controlada quando não existem arquivos."""

    chamadas = []

    def falha_rede(*args, **kwargs):
        chamadas.append(1)
        raise requests.exceptions.ConnectionError(
            "Sem conexão"
        )

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        falha_rede,
    )

    with pytest.raises(RuntimeError):
        connector.download()

    assert len(chamadas) == 3
    assert not connector.XLSX_FILE.exists()


def test_sucesso_primeira_tentativa(connector, monkeypatch):
    """Download bem-sucedido sem novas tentativas."""

    chamadas = []

    resposta = Mock()
    resposta.content = b"download simulado"
    resposta.raise_for_status.return_value = None

    def simular_requisicao(*args, **kwargs):
        chamadas.append(1)
        return resposta

    monkeypatch.setattr(
        "connectors.gt_ipmc_connector.requests.get",
        simular_requisicao,
    )

    resultado = connector.download()

    assert len(chamadas) == 1
    assert resultado == connector.XLSX_FILE
    assert (
        connector.XLSX_FILE.read_bytes()
        == b"download simulado"
    )