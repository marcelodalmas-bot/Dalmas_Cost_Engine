import json
from pathlib import Path

from validators.latam_contract_validator import (
    LatamContractValidator
)


ROOT = Path(__file__).resolve().parent.parent

PROCESSED_DIR = (
    ROOT
    / "data"
    / "processed"
)


def load_json(file_name):

    file_path = (
        PROCESSED_DIR
        / file_name
    )

    assert file_path.exists(), (
        f"Arquivo não encontrado: "
        f"{file_path}"
    )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def test_peru_contract():

    payload = load_json(
        "pe_iupc_2026_10.json"
    )

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok, erros


def test_colombia_contract():

    payload = load_json(
        "co_icoced_latest.json"
    )

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok, erros


def test_country_codes():

    arquivos = [
        "pe_iupc_2026_10.json",
        "co_icoced_latest.json",
    ]

    for arquivo in arquivos:

        payload = load_json(
            arquivo
        )

        assert payload["pais"] in {
            "BR",
            "CO",
            "EC",
            "PE"
        }


def test_data_referencia_consistente():

    arquivos = [
        "pe_iupc_2026_10.json",
        "co_icoced_latest.json",
    ]

    for arquivo in arquivos:

        payload = load_json(
            arquivo
        )

        referencia = (
            f"{payload['ano']}-"
            f"{payload['mes']:02d}"
        )

        assert (
            payload["data_referencia"]
            == referencia
        )