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

# apenas bloco nacional
dados = df.iloc[11:, 0:6]

print(dados.head(20))