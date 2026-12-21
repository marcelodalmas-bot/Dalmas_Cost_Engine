"""
DALMAS COST ENGINE
Guatemala IPMC Parser

Fonte: INE Guatemala
Indicador: IPMC
País: GT
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "data" / "raw" / "gt_ipmc_latest.xlsx"

OUTPUT_FILE = ROOT / "data" / "processed" / "gt_ipmc_latest.json"


MESES = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "setiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12,
}


def limpar_valor(valor):
    if pd.isna(valor):
        return None

    if hasattr(valor, "item"):
        valor = valor.item()

    return valor


def parse_ipmc():

    df = pd.read_excel(
        INPUT_FILE,
        engine="openpyxl"
    )

    colunas = [
        "AÑO",
        "MES",
        "GRUPO",
        "SECCIÓN",
        "SUBSECCIÓN",
        "CÓDIGO ARTÍCULO",
        "NOMBRE ARTÍCULO",
        "UNIDAD DE MEDIDA",
        "ÍNDICE",
    ]

    faltantes = [
        coluna for coluna in colunas
        if coluna not in df.columns
    ]

    if faltantes:
        raise ValueError(
            f"Colunas ausentes: {faltantes}"
        )

    if df.empty:
        raise ValueError("Planilha IPMC vazia")

    anos = df["AÑO"].dropna().unique()
    meses = df["MES"].dropna().unique()

    if len(anos) != 1 or len(meses) != 1:
        raise ValueError(
            "A planilha deve conter apenas "
            "um ano e um mês de referência"
        )

    ano = int(anos[0])

    mes_texto = str(meses[0]).strip().lower()

    mes = MESES.get(mes_texto)

    if mes is None:
        raise ValueError(
            f"Mês desconhecido: {mes_texto}"
        )

    materiais = []

    for _, row in df.iterrows():

        indice = pd.to_numeric(
            row["ÍNDICE"],
            errors="coerce"
        )

        if pd.isna(indice):
            continue

        materiais.append({
            "grupo": limpar_valor(row["GRUPO"]),
            "secao": limpar_valor(row["SECCIÓN"]),
            "subsecao": limpar_valor(row["SUBSECCIÓN"]),
            "codigo": limpar_valor(row["CÓDIGO ARTÍCULO"]),
            "material": limpar_valor(row["NOMBRE ARTÍCULO"]),
            "unidade": limpar_valor(row["UNIDAD DE MEDIDA"]),
            "indice": float(indice),
        })

    resultado = {
        "pais": "GT",
        "fonte": "INE Guatemala",
        "indice": "IPMC",
        "ano": ano,
        "mes": mes,
        "indice_geral": None,
        "variacao_mensal": None,
        "variacao_ano": None,
        "variacao_anual": None,
        "data_referencia": f"{ano}-{mes:02d}",
        "data_coleta": datetime.now(
            timezone.utc
        ).isoformat(),
        "metadados": {
            "quantidade_materiais": len(materiais),
            "arquivo_origem": INPUT_FILE.name,
        },
        "materiais": materiais,
    }

    return resultado


def main():

    resultado = parse_ipmc()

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

    print("IPMC Guatemala processado")

    print(
        "Referência:",
        resultado["data_referencia"]
    )

    print(
        "Materiais:",
        resultado["metadados"]["quantidade_materiais"]
    )

    print("JSON:", OUTPUT_FILE)


if __name__ == "__main__":
    main()