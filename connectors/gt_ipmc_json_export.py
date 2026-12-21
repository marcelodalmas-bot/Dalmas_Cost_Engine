import json

from datetime import datetime
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent

XLSX_FILE = (
    ROOT
    / "data"
    / "raw"
    / "gt_ipmc_latest.xlsx"
)

OUTPUT_FILE = (
    ROOT
    / "data"
    / "processed"
    / "gt_ipmc_latest.json"
)


def main():

    df = pd.read_excel(
        XLSX_FILE,
        engine="openpyxl"
    )

    resultado = {

        "pais": "GT",

        "fonte": "INE",

        "indice": "IPMC",

        "ano": None,
        "mes": None,

        "indice_geral": None,

        "variacao_mensal": None,
        "variacao_ano": None,
        "variacao_anual": None,

        "data_referencia": None,

        "data_coleta":
            datetime.now().isoformat(),

        "metadados": {
            "linhas": len(df),
            "colunas": list(df.columns)
        }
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
