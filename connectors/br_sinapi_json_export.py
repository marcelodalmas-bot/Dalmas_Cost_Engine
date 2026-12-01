import json
from datetime import datetime
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent

CSV_FILE = (
    ROOT
    / "data"
    / "raw"
    / "sinapi_custo_m2.csv"
)

OUTPUT_FILE = (
    ROOT
    / "data"
    / "processed"
    / "br_sinapi_latest.json"
)


def main():

    df = pd.read_csv(
        CSV_FILE,
        sep=";"
    )

    ultimo = df.iloc[-1]

    periodo = str(
        ultimo["periodo_codigo"]
    )

    ano = int(periodo[:4])
    mes = int(periodo[4:])

    resultado = {
        "pais": "BR",
        "fonte": "IBGE/SIDRA",
        "indice": "SINAPI",

        "ano": ano,
        "mes": mes,

        "indice_geral": float(
            ultimo["valor"]
        ),

        "variacao_mensal": None,
        "variacao_ano": None,
        "variacao_anual": None,

        "data_referencia":
            f"{ano}-{mes:02d}",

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
        json.dumps(
            resultado,
            ensure_ascii=False,
            indent=4
        )
    )


if __name__ == "__main__":
    main()