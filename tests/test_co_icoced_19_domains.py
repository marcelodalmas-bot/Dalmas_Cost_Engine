"""Cobertura geográfica ICOCED: todos os 19 domínios do Anexo 1.

Os testes de unidade usam uma planilha SINTÉTICA com valores distintos por
coluna; o teste opcional de integração usa o XLSX oficial local, sem internet.
"""

from pathlib import Path

import pandas as pd
import pytest

from connectors import co_icoced_geo_parser as geo


DOMINIOS = [
    "Valle del Aburra*",
    "Barranquilla AM*",
    "Bogotá_Cundinamarca AR*",
    "Cartagena AU*",
    "Tunja AU*",
    "Manizales AU*",
    "Popayán AU*",
    "Valledupar AU*",
    "Montería AU*",
    "Neiva AU*",
    "Santa Marta AU*",
    "Villavicencio AU*",
    "Pasto AU*",
    "Cúcuta AM*",
    "Armenia AU*",
    "Centro Occidente AM*",
    "Bucaramanga AM*",
    "Ibagué AU*",
    "Cali AU*",
]


@pytest.fixture
def planilha_sintetica(tmp_path, monkeypatch):
    """Estrutura real dos cabeçalhos, com índices artificiais inequívocos."""
    tabela = pd.DataFrame([[None] * 82 for _ in range(14)])
    tabela.iat[11, 0] = 2026
    tabela.iat[11, 1] = "Septiembre"
    tabela.iat[12, 1] = "Octubre"
    for ordem, dominio in enumerate(DOMINIOS):
        coluna = 6 + ordem * 4
        tabela.iat[7, coluna] = dominio
        tabela.iat[9, coluna] = "Número índice"
        tabela.iat[10, coluna + 1] = "Mensual"
        # Valores intencionalmente sintéticos, não são dados DANE.
        valores = (100.0 + ordem, 0.1 + ordem / 100, 3.0 + ordem, 4.0 + ordem)
        for deslocamento, valor in enumerate(valores):
            tabela.iat[12, coluna + deslocamento] = valor
    monkeypatch.setattr(geo.pd, "read_excel", lambda *args, **kwargs: tabela.copy())
    arquivo = tmp_path / "icoced_sintetico.xlsx"
    arquivo.touch()
    return arquivo


def test_descobre_todos_os_dominios(planilha_sintetica):
    nomes = geo.listar_dominios(planilha_sintetica)
    assert nomes == DOMINIOS
    assert len(nomes) == 19


@pytest.mark.parametrize("ordem,dominio", list(enumerate(DOMINIOS)))
def test_consulta_cada_dominio_sem_trocar_colunas(planilha_sintetica, ordem, dominio):
    resultado = geo.consultar_icoced(dominio, 2026, 10, planilha_sintetica)
    assert resultado["pais"] == "CO"
    assert resultado["indice"] == "ICOCED"
    assert resultado["data_referencia"] == "2026-10"
    assert resultado["indice_geral"] == pytest.approx(100.0 + ordem)
    assert resultado["variacao_mensal"] == pytest.approx(0.1 + ordem / 100)
    assert resultado["variacao_ano"] == pytest.approx(3.0 + ordem)
    assert resultado["variacao_anual"] == pytest.approx(4.0 + ordem)
    assert resultado["metadados"]["dominio_geografico"] == dominio.rstrip("* ")
    assert resultado["metadados"]["mapeamento_municipal"] is False


def test_sem_dominio_inventa_nada(planilha_sintetica):
    with pytest.raises(ValueError, match="Domínio"):
        geo.consultar_icoced("Cidade inexistente", 2026, 10, planilha_sintetica)


def test_sem_periodo_inventa_nada(planilha_sintetica):
    with pytest.raises(LookupError, match="Referência"):
        geo.consultar_icoced("Tunja AU", 2026, 11, planilha_sintetica)


def test_anexo_oficial_local_tem_19_dominios():
    """Integração opcional: não força o CI a baixar o arquivo do DANE."""
    arquivo = Path(__file__).resolve().parent.parent / "data" / "raw" / "co_icoced_oct2026.xlsx"
    if not arquivo.exists():
        pytest.skip("Anexo ICOCED outubro/2026 não disponível no ambiente")
    dominios = geo.listar_dominios(arquivo)
    assert set(dominios) == set(DOMINIOS)
