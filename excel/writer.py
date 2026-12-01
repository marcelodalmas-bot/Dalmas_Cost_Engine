import pandas as pd


def export_excel(data):

    rows = []

    for item in data:

        rows.append(
            {
                "Patrimonio": item["codigo"],
                "Descrição": item["descricao"],
                "Tipo": item["classificacao"]
            }
        )

    df = pd.DataFrame(rows)

    df.to_excel(
        "output/resultado.xlsx",
        index=False
    )