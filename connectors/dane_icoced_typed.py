import pandas as pd

FILE = (
    "https://www.dane.gov.co/files/"
    "operaciones/ICOCED/"
    "anex-ICOCED-sep2026.xlsx"
)

df = pd.read_excel(
    FILE,
    sheet_name="Anexo 1",
    header=None
)

df = df.iloc[11:, 0:6].copy()

df.columns = [
    "ano",
    "mes",
    "indice",
    "variacao_mensal",
    "variacao_ano",
    "variacao_anual"
]

df["ano"] = df["ano"].ffill()

for campo in [
    "indice",
    "variacao_mensal",
    "variacao_ano",
    "variacao_anual"
]:
    df[campo] = pd.to_numeric(
        df[campo],
        errors="coerce"
    )

df["ano"] = pd.to_numeric(
    df["ano"],
    errors="coerce"
).astype("Int64")

print(df.head(15))

print("\nTIPOS:")
print(df.dtypes)

print("\nESTATÍSTICAS:")
print(df.describe())