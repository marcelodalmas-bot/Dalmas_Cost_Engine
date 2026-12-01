import requests
import pandas as pd

url = (
    "https://apisidra.ibge.gov.br/values/"
    "t/2296"
    "/n1/1"
    "/p/last"
)

payload = requests.get(url, timeout=30).json()

metadata = payload[0]
records = payload[1:]

print("=== METADATA ===")
print(metadata)

df = pd.DataFrame(records)

print("\n=== COLUNAS ===")
print(df.columns.tolist())

print("\n=== HEAD ===")
print(df.head())
