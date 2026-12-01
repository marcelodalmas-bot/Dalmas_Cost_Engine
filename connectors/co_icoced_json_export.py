import json
from datetime import datetime
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent

CSV_FILE = (
    ROOT
    / "data"
    / "raw"
    / "co_icoced.csv"
)

OUTPUT_FILE = (
    ROOT
    / "data"
    / "processed"
    / "co_icoced_latest.json"
)


MESES_ES = {
    "Enero": 1,
    "Febrero": 2,
    "Marzo": 3,
    "Abril": 4,
    "Mayo": 5,
    "Junio": 6,
    "Julio": 7,
    "Agosto": 8,
    "Septiembre": 9,
    "Octubre": 10,
    "Noviembre": 11,
    "Diciembre": 12,
}


def main():

    df = pd.read_csv(
        CSV_FILE,
        sep=";"
    )

    ultimo = df.iloc[-1]

    mes_nome = str(
        ultimo["mes"]
    ).strip()

    mes_numero = (
        MESES_ES.get(
            mes_nome,
            None
        )
    )

    if mes_numero is None:

        raise ValueError(
            f"Mês não reconhecido: {mes_nome}"
        )

    resultado = {

        "pais": "CO",
        "fonte": "DANE",
        "indice": "ICOCED",

        "ano": int(
            ultimo["ano"]
        ),

        "mes": mes_numero,

        "indice_geral": float(
            ultimo["indice"]
        ),

        "variacao_mensal": float(
            ultimo["variacao_mensal"]
        ),

        "variacao_ano": float(
            ultimo["variacao_ano"]
        ),

        "variacao_anual": (
            None
            if pd.isna(
                ultimo["variacao_anual"]
            )
            else float(
                ultimo["variacao_anual"]
            )
        ),

        "data_referencia":
            f"{int(ultimo['ano'])}-{mes_numero:02d}",

        "data_coleta":
            datetime.now().isoformat(),

        "metadados": {}
    }

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            resultado,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(
        f"JSON salvo em: {OUTPUT_FILE}"
    )

    print(
        json.dumps(
            resultado,
            ensure_ascii=False,
            indent=4
        )
    )


if __name__ == "__main__":
    main()