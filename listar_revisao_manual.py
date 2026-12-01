import pandas as pd

df = pd.read_excel("resultado_classificacao.xlsx")

revisao = df[
    df["TIPOLOGIA_CLASSIFICADA"]
    == "REVISAO_MANUAL"
]

print()

print(f"Total restantes: {len(revisao)}")

print()

for _, row in revisao.iterrows():

    print(
        row["Patrimonio"],
        "-",
        row["Descripción"]
    )