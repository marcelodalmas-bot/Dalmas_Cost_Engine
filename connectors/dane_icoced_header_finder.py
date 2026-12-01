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

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 300)

print(df.head(25))