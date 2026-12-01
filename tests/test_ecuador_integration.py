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
        / "ec_ipco_2020_10.json"
    )

    with open(
        arquivo,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def test_ecuador_contract():

    payload = load_json()

    ok, erros = (
        LatamContractValidator.validate(
            payload
        )
    )

    assert ok, erros


def test_ecuador_country():

    payload = load_json()

    assert payload["pais"] == "EC"


def test_ecuador_source():

    payload = load_json()

    assert payload["fonte"] == "INEC"


def test_ecuador_index():

    payload = load_json()

    assert payload["indice"] == "IPCO"


def test_ecuador_reference():

    payload = load_json()

    referencia = (
        f"{payload['ano']}-"
        f"{payload['mes']:02d}"
    )

    assert (
        payload["data_referencia"]
        == referencia
    )