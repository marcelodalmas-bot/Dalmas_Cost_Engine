from datetime import datetime


class LatamContractValidator:

    VALID_COUNTRIES = {
        "BR",
        "CO",
        "EC",
        "PE"
    }

    REQUIRED_FIELDS = {
        "pais": str,
        "fonte": str,
        "indice": str,

        "ano": int,
        "mes": int,

        "indice_geral": (
            float,
            int,
            type(None)
        ),

        "variacao_mensal": (
            float,
            int,
            type(None)
        ),

        "variacao_ano": (
            float,
            int,
            type(None)
        ),

        "variacao_anual": (
            float,
            int,
            type(None)
        ),

        "data_referencia": str,
        "data_coleta": str,

        "metadados": dict
    }

    @classmethod
    def validate(cls, payload):

        errors = []

        # Campos obrigatórios

        for field in cls.REQUIRED_FIELDS:

            if field not in payload:

                errors.append(
                    f"Campo obrigatório ausente: {field}"
                )

        if errors:
            return False, errors

        # Tipos

        for field, expected_type in cls.REQUIRED_FIELDS.items():

            value = payload[field]

            if not isinstance(
                value,
                expected_type
            ):

                errors.append(
                    f"{field}: tipo inválido"
                )

        if errors:
            return False, errors

        # País

        if payload["pais"] not in cls.VALID_COUNTRIES:

            errors.append(
                "pais inválido"
            )

        # Mês

        if payload["mes"] < 1 or payload["mes"] > 12:

            errors.append(
                "mes deve estar entre 1 e 12"
            )

        # Ano

        if payload["ano"] < 2000:

            errors.append(
                "ano inválido"
            )

        # Data referência

        referencia_esperada = (
            f"{payload['ano']}-"
            f"{payload['mes']:02d}"
        )

        if (
            payload["data_referencia"]
            != referencia_esperada
        ):

            errors.append(
                "data_referencia inconsistente"
            )

        # Data coleta

        try:

            datetime.fromisoformat(
                payload["data_coleta"]
            )

        except Exception:

            errors.append(
                "data_coleta inválida"
            )

        return (
            len(errors) == 0,
            errors
        )