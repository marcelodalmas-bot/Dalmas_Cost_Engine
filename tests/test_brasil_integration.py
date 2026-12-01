import json
from pathlib import Path

from validators.latam_contract_validator import (
    LatamContractValidator
)

ROOT = Path(__file__).resolve().parent.parent


def load_json():

    arquivo = (
        ROOT
        / "data"
        / "processed"
        / "br_sinapi_latest.json"
    )

    assert arquivo.exists(), (
        f"Arquivo não encontrado: {arquivo}"
    )

    with open(
        arquivo,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def test_brasil_contract():

    payload = load_json()

    ok, erros = (
        LatamContractValidator.validate(
            payload
        )
    )

    assert ok, erros


def test_brasil_country():

    payload = load_json()

    assert payload["pais"] == "BR"


def test_brasil_source():

    payload = load_json()

    assert payload["fonte"] == "IBGE/SIDRA"


def test_brasil_index():

    payload = load_json()

    assert payload["indice"] == "SINAPI"


def test_brasil_reference():

    payload = load_json()

    referencia = (
        f"{payload['ano']}-"
        f"{payload['mes']:02d}"
    )

    assert (
        payload["data_referencia"]
        == referencia
    )


def test_brasil_metadata():

    payload = load_json()

    assert isinstance(
        payload["metadados"],
        dict
    )