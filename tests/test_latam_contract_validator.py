from validators.latam_contract_validator import (
    LatamContractValidator
)


def payload_valido():

    return {
        "pais": "CO",
        "fonte": "DANE",
        "indice": "ICOCED",

        "ano": 2026,
        "mes": 9,

        "indice_geral": 136.03,

        "variacao_mensal": -0.13,
        "variacao_ano": 6.94,
        "variacao_anual": 7.12,

        "data_referencia": "2026-09",
        "data_coleta": "2026-11-29T17:59:57",

        "metadados": {}
    }


def test_payload_valido():

    ok, erros = (
        LatamContractValidator
        .validate(payload_valido())
    )

    assert ok is True
    assert erros == []


def test_campo_obrigatorio_ausente():

    payload = payload_valido()

    del payload["pais"]

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "pais" in erro
        for erro in erros
    )


def test_pais_invalido():

    payload = payload_valido()

    payload["pais"] = "AR"

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "pais inválido" in erro
        for erro in erros
    )


def test_mes_invalido():

    payload = payload_valido()

    payload["mes"] = 13

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "mes deve estar entre 1 e 12"
        in erro
        for erro in erros
    )


def test_ano_invalido():

    payload = payload_valido()

    payload["ano"] = 1999

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "ano inválido" in erro
        for erro in erros
    )


def test_data_referencia_invalida():

    payload = payload_valido()

    payload["data_referencia"] = "2026-10"

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "data_referencia inconsistente"
        in erro
        for erro in erros
    )


def test_data_coleta_invalida():

    payload = payload_valido()

    payload["data_coleta"] = "abc"

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "data_coleta inválida"
        in erro
        for erro in erros
    )


def test_tipo_mes_incorreto():

    payload = payload_valido()

    payload["mes"] = "Setembro"

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "mes: tipo inválido"
        in erro
        for erro in erros
    )


def test_metadados_deve_ser_dict():

    payload = payload_valido()

    payload["metadados"] = []

    ok, erros = (
        LatamContractValidator
        .validate(payload)
    )

    assert ok is False

    assert any(
        "metadados: tipo inválido"
        in erro
        for erro in erros
    )