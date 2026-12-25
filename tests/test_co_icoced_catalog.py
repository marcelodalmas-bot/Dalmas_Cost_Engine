"""Testes do catálogo geográfico ICOCED, sem rede ou XLSX.

Validam o catálogo real e cenários inválidos em arquivos temporários.
"""

import json
from pathlib import Path

import pytest

from connectors import co_icoced_geo_parser as geo

CATALOGO = Path(__file__).resolve().parent.parent / "config" / "co_icoced_geography.json"


@pytest.fixture
def catalogo():
    return json.loads(CATALOGO.read_text(encoding="utf-8"))


def gravar_catalogo(tmp_path, dados):
    caminho = tmp_path / "catalogo.json"
    caminho.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    return caminho


def test_catalogo_real_tem_19_dominios(catalogo):
    assert catalogo["pais"] == "CO"
    assert catalogo["indicador"] == "ICOCED"
    assert catalogo["fonte"] == "DANE"
    assert len(catalogo["dominios"]) == 19
    assert len({geo._normalize(d["nome"]) for d in catalogo["dominios"]}) == 19
    geo.carregar_catalogo(CATALOGO)


@pytest.mark.parametrize("municipio,dominio", [
    ("Cali", "Cali AU"),
    ("Palmira", "Cali AU"),
    ("Jamundí", "Cali AU"),
    ("Yumbo", "Cali AU"),
    ("Bogotá", "Bogotá_Cundinamarca AR"),
    ("Medellín", "Valle del Aburra"),
])
def test_municipios_mapeados(catalogo, municipio, dominio):
    _, aliases = geo.carregar_catalogo(CATALOGO)
    assert aliases[geo._normalize(municipio)] == dominio
    entrada = next(d for d in catalogo["dominios"] if d["nome"] == dominio)
    assert municipio in entrada["municipios_confirmados"]


def test_cali_au_tem_quatro_municipios_confirmados(catalogo):
    entrada = next(d for d in catalogo["dominios"] if d["nome"] == "Cali AU")
    assert entrada["composicao_municipal_completa_verificada"] is True
    assert set(entrada["municipios_confirmados"]) == {"Cali", "Palmira", "Jamundí", "Yumbo"}


def test_aliases_apontam_para_dominios_cadastrados(catalogo):
    nomes = {geo._normalize(d["nome"]) for d in catalogo["dominios"]}
    for destino in catalogo["aliases_consulta"].values():
        assert geo._normalize(destino) in nomes


def test_rejeita_dominio_duplicado(tmp_path, catalogo):
    catalogo["dominios"].append(dict(catalogo["dominios"][0]))
    with pytest.raises(ValueError, match="duplicados"):
        geo.carregar_catalogo(gravar_catalogo(tmp_path, catalogo))


def test_rejeita_alias_para_dominio_inexistente(tmp_path, catalogo):
    catalogo["aliases_consulta"]["cidade-ficticia"] = "Domínio inexistente"
    with pytest.raises(ValueError, match="não cadastrado"):
        geo.carregar_catalogo(gravar_catalogo(tmp_path, catalogo))


@pytest.mark.parametrize("campo,valor", [("dominios", None), ("aliases_consulta", [])])
def test_rejeita_estrutura_invalida(tmp_path, catalogo, campo, valor):
    catalogo[campo] = valor
    with pytest.raises(ValueError, match="inválido"):
        geo.carregar_catalogo(gravar_catalogo(tmp_path, catalogo))


def test_rejeita_json_malformado(tmp_path):
    caminho = tmp_path / "invalido.json"
    caminho.write_text("{isto não é json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        geo.carregar_catalogo(caminho)


def test_normalizacao_de_aliases(catalogo):
    _, aliases = geo.carregar_catalogo(CATALOGO)
    assert aliases[geo._normalize("BOGOTÁ")] == "Bogotá_Cundinamarca AR"
    assert aliases[geo._normalize("Medellin")] == "Valle del Aburra"
    assert aliases[geo._normalize("JAMUNDI")] == "Cali AU"
