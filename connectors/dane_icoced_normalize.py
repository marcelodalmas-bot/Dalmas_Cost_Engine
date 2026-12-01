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

print(df.head(20))

print("\n")
print(df.dtypes)

print("\n")
print(f"Registros: {len(df)}")
