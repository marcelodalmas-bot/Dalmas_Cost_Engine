import pytest

pytestmark = pytest.mark.skip(
    reason="Bolivia connector not implemented yet"
)

import json
from pathlib import Path

from validators.latam_contract_validator import (
    LatamContractValidator
)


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
        / "bo_icc_latest.json"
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


def test_bolivia_contract():

    payload = load_json()

    ok, erros = (
        LatamContractValidator.validate(
            payload
        )
    )

    assert ok, erros


def test_bolivia_country():

    payload = load_json()

    assert payload["pais"] == "BO"


def test_bolivia_source():

    payload = load_json()

    assert payload["fonte"] == "INE"


def test_bolivia_index():

    payload = load_json()

    assert payload["indice"] == "ICC"


def test_bolivia_reference():

    payload = load_json()

    referencia = (
        f"{payload['ano']}-"
        f"{payload['mes']:02d}"
    )

    assert (
        payload["data_referencia"]
        == referencia
    )


def test_bolivia_metadata():

    payload = load_json()

    assert isinstance(
        payload["metadados"],
        dict
    )