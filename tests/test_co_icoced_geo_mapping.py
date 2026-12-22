"""Mapeamento municipal ICOCED: quatro municípios para o domínio Cali AU.

Testes offline, com Anexo 1 sintético: não acessam DANE nem dados reais.
"""

import pandas as pd
import pytest

from connectors import co_icoced_geo_parser as geo


@pytest.fixture
def anexo(monkeypatch, tmp_path):
    # Reproduz somente a estrutura necessária do Anexo 1 do ICOCED.
    tabela = pd.DataFrame([[None] * 82 for _ in range(14)])
    tabela.iat[7, 78] = "Cali AU*"
    tabela.iat[9, 78] = "Número índice"
    tabela.iat[10, 79] = "Mensual"
    tabela.iat[11, 0] = 2026
    tabela.iat[11, 1] = "Agosto"
    tabela.iat[12, 1] = "Octubre"
    for j, value in enumerate((133.71, -0.01, 6.04, 6.06)):
        tabela.iat[11, 78 + j] = value
    for j, value in enumerate((133.74, 0.17, 6.07, 6.82)):
        tabela.iat[12, 78 + j] = value

    monkeypatch.setattr(geo.pd, "read_excel", lambda *args, **kwargs: tabela.copy())
    caminho = tmp_path / "icoced.xlsx"
    caminho.touch()  # consulta exige somente que o caminho exista
    return caminho


@pytest.mark.parametrize("municipio", ["Cali", "Palmira", "Jamundí", "Yumbo"])
def test_municipio_associado_ao_dominio_cali_au(anexo, municipio):
    dados = geo.consultar_icoced(municipio, 2026, 10, anexo)
    assert dados["pais"] == "CO"
    assert dados["indice"] == "ICOCED"
    assert dados["data_referencia"] == "2026-10"
    assert dados["indice_geral"] == pytest.approx(133.74)
    assert dados["variacao_mensal"] == pytest.approx(0.17)
    assert dados["variacao_ano"] == pytest.approx(6.07)
    assert dados["variacao_anual"] == pytest.approx(6.82)
    meta = dados["metadados"]
    assert meta["dominio_geografico"] == "Cali AU"
    assert meta["municipio_consultado"] == municipio
    assert meta["cidade_consultada"] == municipio
    assert meta["mapeamento_municipal"] is True
    assert set(meta["municipios_abrangidos"]) == {"Cali", "Palmira", "Jamundí", "Yumbo"}


def test_palmira_agosto_2026(anexo):
    dados = geo.consultar_icoced("Palmira", 2026, 8, anexo)
    assert dados["data_referencia"] == "2026-08"
    assert dados["indice_geral"] == pytest.approx(133.71)
    assert dados["variacao_mensal"] == pytest.approx(-0.01)
    assert dados["variacao_ano"] == pytest.approx(6.04)
    assert dados["variacao_anual"] == pytest.approx(6.06)


@pytest.mark.parametrize("alias", ["jamundi", "JAMUNDÍ", "palmira", "YUMBO"])
def test_normalizacao_municipio(anexo, alias):
    dados = geo.consultar_icoced(alias, 2026, 10, anexo)
    assert dados["metadados"]["dominio_geografico"] == "Cali AU"
    assert dados["metadados"]["cidade_consultada"] == alias


def test_dominio_direto(anexo):
    dados = geo.consultar_icoced("Cali AU", 2026, 10, anexo)
    assert dados["metadados"]["dominio_geografico"] == "Cali AU"
    assert dados["metadados"]["mapeamento_municipal"] is False


def test_municipio_desconhecido_nao_recebe_indice_de_cali(anexo):
    with pytest.raises(ValueError, match="Domínio"):
        geo.consultar_icoced("Municipio inexistente", 2026, 10, anexo)


def test_mes_nao_encontrado_nao_inventa_valor(anexo):
    with pytest.raises(LookupError, match="Referência"):
        geo.consultar_icoced("Palmira", 2026, 7, anexo)
