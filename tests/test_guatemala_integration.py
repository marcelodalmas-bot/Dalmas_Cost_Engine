"""Integração local GT: XLSX IPMC -> parser -> JSON -> contrato LATAM.

Não acessa a rede. Na ausência do XLSX oficial, marca skip (útil no CI).
"""

import json
from pathlib import Path

import pytest

from connectors import gt_ipmc_parser as parser


ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data" / "raw" / "gt_ipmc_latest.xlsx"
REQUIRED = {
    "pais", "fonte", "indice", "ano", "mes", "indice_geral",
    "variacao_mensal", "variacao_ano", "variacao_anual",
    "data_referencia", "data_coleta", "metadados",
}


@pytest.fixture
def payload_gt(monkeypatch):
    if not XLSX.is_file():
        pytest.skip("XLSX IPMC Guatemala não disponível: data/raw/gt_ipmc_latest.xlsx")
    monkeypatch.setattr(parser, "INPUT_FILE", XLSX)
    return parser.parse_ipmc()


def test_guatemala_xlsx_para_contrato_latam(payload_gt):
    dados = payload_gt
    assert REQUIRED <= dados.keys()
    assert dados["pais"] == "GT"
    assert dados["indice"] == "IPMC"
    assert dados["fonte"] == "INE Guatemala"
    assert isinstance(dados["ano"], int)
    assert isinstance(dados["mes"], int) and 1 <= dados["mes"] <= 12
    assert dados["data_referencia"] == f"{dados['ano']}-{dados['mes']:02d}"
    assert isinstance(dados["data_coleta"], str) and dados["data_coleta"]
    assert isinstance(dados["metadados"], dict)
    assert dados["indice_geral"] is None  # não inventar índice agregado

    materiais = dados["materiais"]
    assert materiais, "Nenhum material com índice válido foi extraído"
    assert dados["metadados"]["quantidade_materiais"] == len(materiais)
    for material in materiais:
        assert material["material"] and isinstance(material["material"], str)
        assert isinstance(material["indice"], float)
        assert material["indice"] > 0


def test_guatemala_json_roundtrip(payload_gt, tmp_path):
    destino = tmp_path / "gt_ipmc_latest.json"
    destino.write_text(json.dumps(payload_gt, ensure_ascii=False, indent=2), encoding="utf-8")
    recebido = json.loads(destino.read_text(encoding="utf-8"))
    assert recebido == payload_gt
    assert len(recebido["materiais"]) == recebido["metadados"]["quantidade_materiais"]
