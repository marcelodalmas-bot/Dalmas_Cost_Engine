"""Testes unitários independentes da rede e do XLSX oficial do IPMC Guatemala."""

import json

import pandas as pd
import pytest

from connectors import gt_ipmc_parser as parser


@pytest.fixture
def planilha():
    """Planilha pequena e sintética com o esquema real do IPMC."""
    return pd.DataFrame(
        [
            {
                "AÑO": 2026,
                "MES": "Septiembre",
                "GRUPO": "A",
                "SECCIÓN": 1,
                "SUBSECCIÓN": float("nan"),
                "CÓDIGO ARTÍCULO": 1,
                "NOMBRE ARTÍCULO": "Material de exemplo A",
                "UNIDAD DE MEDIDA": "unidad",
                "ÍNDICE": 142.05,
            },
            {
                "AÑO": 2026,
                "MES": "Septiembre",
                "GRUPO": "B",
                "SECCIÓN": 2,
                "SUBSECCIÓN": 3,
                "CÓDIGO ARTÍCULO": 2,
                "NOMBRE ARTÍCULO": "Material de exemplo B",
                "UNIDAD DE MEDIDA": "metro cúbico",
                "ÍNDICE": 170.36,
            },
        ]
    )


def simular_excel(monkeypatch, planilha):
    monkeypatch.setattr(parser.pd, "read_excel", lambda *args, **kwargs: planilha.copy())


def test_extrai_campos_obrigatorios(monkeypatch, planilha):
    simular_excel(monkeypatch, planilha)
    dados = parser.parse_ipmc()

    assert dados["pais"] == "GT"
    assert dados["fonte"] == "INE Guatemala"
    assert dados["indice"] == "IPMC"
    assert dados["ano"] == 2026
    assert dados["mes"] == 9
    assert dados["data_referencia"] == "2026-09"
    assert dados["indice_geral"] is None
    assert dados["variacao_mensal"] is None
    assert dados["variacao_ano"] is None
    assert dados["variacao_anual"] is None
    assert isinstance(dados["data_coleta"], str)


def test_materiais_e_indices(monkeypatch, planilha):
    simular_excel(monkeypatch, planilha)
    dados = parser.parse_ipmc()

    assert dados["metadados"]["quantidade_materiais"] == 2
    assert len(dados["materiais"]) == 2
    assert dados["materiais"][0]["codigo"] == 1
    assert dados["materiais"][0]["indice"] == pytest.approx(142.05)
    assert dados["materiais"][0]["subsecao"] is None
    assert dados["materiais"][1]["indice"] == pytest.approx(170.36)


def test_ignora_linha_com_indice_invalido(
    monkeypatch,
    planilha
):
    # Permite valores numéricos e texto na mesma coluna
    planilha["ÍNDICE"] = planilha["ÍNDICE"].astype(object)

    # Simula um índice inválido
    planilha.loc[1, "ÍNDICE"] = "sem dado"

    simular_excel(monkeypatch, planilha)

    dados = parser.parse_ipmc()

    assert len(dados["materiais"]) == 1

    assert (
        dados["metadados"]["quantidade_materiais"]
        == 1
    )


def test_rejeita_coluna_ausente(monkeypatch, planilha):
    simular_excel(monkeypatch, planilha.drop(columns=["ÍNDICE"]))
    with pytest.raises(ValueError, match="Colunas ausentes"):
        parser.parse_ipmc()


def test_rejeita_planilha_vazia(monkeypatch, planilha):
    simular_excel(monkeypatch, planilha.iloc[0:0])
    with pytest.raises(ValueError, match="vazia"):
        parser.parse_ipmc()


def test_rejeita_referencias_diferentes(monkeypatch, planilha):
    planilha.loc[1, "MES"] = "Octubre"
    simular_excel(monkeypatch, planilha)
    with pytest.raises(ValueError, match="apenas"):
        parser.parse_ipmc()


def test_rejeita_mes_desconhecido(monkeypatch, planilha):
    planilha["MES"] = "Mês inexistente"
    simular_excel(monkeypatch, planilha)
    with pytest.raises(ValueError, match="Mês desconhecido"):
        parser.parse_ipmc()


def test_main_grava_json_em_diretorio_temporario(monkeypatch, planilha, tmp_path, capsys):
    simular_excel(monkeypatch, planilha)
    destino = tmp_path / "processed" / "gt_ipmc_latest.json"
    monkeypatch.setattr(parser, "OUTPUT_FILE", destino)

    parser.main()

    assert destino.is_file()
    dados = json.loads(destino.read_text(encoding="utf-8"))
    assert dados["pais"] == "GT"
    assert len(dados["materiais"]) == 2
    assert "IPMC Guatemala processado" in capsys.readouterr().out
