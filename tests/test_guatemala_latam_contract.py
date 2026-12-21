import json
from pathlib import Path

import pytest

from validators.latam_contract_validator import (
    LatamContractValidator
)


ROOT = Path(__file__).resolve().parent.parent

JSON_FILE = (
    ROOT
    / "data"
    / "processed"
    / "gt_ipmc_latest.json"
)


@pytest.fixture
def guatemala_json():

    if not JSON_FILE.exists():
        pytest.skip(
            "JSON Guatemala não encontrado"
        )

    with open(
        JSON_FILE,
        "r",
        encoding="utf-8"
    ) as arquivo:

        return json.load(arquivo)


def test_guatemala_latam_contract(guatemala_json):

    validator = LatamContractValidator()

    validator.validate(guatemala_json)


def test_guatemala_country(guatemala_json):

    assert guatemala_json["pais"] == "GT"


def test_guatemala_index(guatemala_json):

    assert guatemala_json["indice"] == "IPMC"


def test_guatemala_reference(guatemala_json):

    assert guatemala_json["data_referencia"] == "2026-09"


def test_guatemala_materials(guatemala_json):

    materiais = guatemala_json["materiais"]

    assert len(materiais) == 89

    assert all(
        isinstance(material["indice"], (int, float))
        for material in materiais
    )