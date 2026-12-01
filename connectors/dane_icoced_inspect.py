import pandas as pd

FILE = (
    "https://www.dane.gov.co/files/"
    "operaciones/ICOCED/"
    "anex-ICOCED-sep2026.xlsx"
)

xls = pd.ExcelFile(FILE)

for aba in [
    "Índice",
    "Anexo 1",
    "Anexo 2.1",
    "Anexo 2.2"
]:
    print("\n")
    print("=" * 80)
    print("ABA:", aba)
    print("=" * 80)

    df = pd.read_excel(
        FILE,
        sheet_name=aba
    )

    print(df.head(10))
    print("\nCOLUNAS:")
    print(df.columns.tolist())