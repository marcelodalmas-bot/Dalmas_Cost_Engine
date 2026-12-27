"""Testes offline do mapeamento ICOCED: Bogotá e Medellín.

Os valores de outubro/2026 reproduzem os resultados já conferidos no
Anexo 1 do DANE. A fixture usa um DataFrame sintético e não acessa a rede.
"""

import pandas as pd
import pytest

from connectors import co_icoced_geo_parser as parser


@pytest.fixture
def planilha_icoced(monkeypatch, tmp_path):
    tabela = pd.DataFrame([[None] * 82 for _ in range(14)])
    dominios = {
        6: ("Valle del Aburra*", (136.22, 0.17, 7.28, 7.99)),
        14: ("Bogotá_Cundinamarca AR*", (137.55, 0.20, 7.16, 7.72)),
    }
    for coluna, (nome, valores) in dominios.items():
        tabela.iat[7, coluna] = nome
        tabela.iat[9, coluna] = "Número índice"
        tabela.iat[10, coluna + 1] = "Mensual"
        for deslocamento, valor in enumerate(valores):
            tabela.iat[12, coluna + deslocamento] = valor
    tabela.iat[11, 0] = 2026
    tabela.iat[11, 1] = "Septiembre"
    tabela.iat[12, 1] = "Octubre"

    monkeypatch.setattr(
        parser.pd, "read_excel", lambda *args, **kwargs: tabela.copy()
    )
    arquivo = tmp_path / "co_icoced_oct2026.xlsx"
    arquivo.touch()
    return arquivo


@pytest.mark.parametrize(
    ("cidade", "dominio", "indice", "mensal", "ano", "anual"),
    [
        ("Bogota", "Bogotá_Cundinamarca AR", 137.55, 0.20, 7.16, 7.72),
        ("Bogotá", "Bogotá_Cundinamarca AR", 137.55, 0.20, 7.16, 7.72),
        ("Medellin", "Valle del Aburra", 136.22, 0.17, 7.28, 7.99),
        ("Medellín", "Valle del Aburra", 136.22, 0.17, 7.28, 7.99),
        ("Medelin", "Valle del Aburra", 136.22, 0.17, 7.28, 7.99),
    ],
)
def test_mapeamento_municipal_e_indices(
    planilha_icoced, cidade, dominio, indice, mensal, ano, anual
):
    resultado = parser.consultar_icoced(
        cidade=cidade, ano=2026, mes=10, arquivo=planilha_icoced
    )
    assert resultado["pais"] == "CO"
    assert resultado["fonte"] == "DANE"
    assert resultado["indice"] == "ICOCED"
    assert resultado["data_referencia"] == "2026-10"
    assert resultado["indice_geral"] == pytest.approx(indice)
    assert resultado["variacao_mensal"] == pytest.approx(mensal)
    assert resultado["variacao_ano"] == pytest.approx(ano)
    assert resultado["variacao_anual"] == pytest.approx(anual)

    meta = resultado["metadados"]
    assert meta["dominio_geografico"] == dominio
    assert meta["municipio_consultado"] == cidade
    assert meta["cidade_consultada"] == cidade
    assert meta["mapeamento_municipal"] is True
    municipios = meta["municipios_abrangidos"]

    assert isinstance(municipios, list)

    if meta["dominio_geografico"] == "Bogotá_Cundinamarca AR":
        assert len(municipios) == 13
        assert "Bogotá" in municipios

    elif meta["dominio_geografico"] == "Valle del Aburra":
        assert len(municipios) == 11
        assert "Medellín" in municipios
    assert meta["planilha"] == "Anexo 1"


@pytest.mark.parametrize(
    ("dominio", "indice"),
    [
        ("Bogotá_Cundinamarca AR", 137.55),
        ("Valle del Aburra", 136.22),
    ],
)
def test_consulta_pelo_nome_do_dominio(planilha_icoced, dominio, indice):
    resultado = parser.consultar_icoced(dominio, 2026, 10, planilha_icoced)
    assert resultado["indice_geral"] == pytest.approx(indice)
    assert resultado["metadados"]["mapeamento_municipal"] is False


def test_municipio_desconhecido_nao_recebe_indice_arbitrario(planilha_icoced):
    with pytest.raises(ValueError, match="Domínio"):
        parser.consultar_icoced("Municipio desconhecido", 2026, 10, planilha_icoced)


def test_referencia_nao_disponivel_nao_inventa_dados(planilha_icoced):
    with pytest.raises(LookupError, match="Referência"):
        parser.consultar_icoced("Bogota", 2026, 11, planilha_icoced)
