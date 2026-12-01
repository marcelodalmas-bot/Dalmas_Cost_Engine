import pandas as pd

FILE = (
    "https://www.dane.gov.co/files/"
    "operaciones/ICOCED/"
    "anex-ICOCED-sep2026.xlsx"
)

xls = pd.ExcelFile(FILE)

print("\n=== ABAS ===")
print(xls.sheet_names)