from pathlib import Path

ROOT = Path(".")

print("\n" + "="*70)
print("AUDITORIA DALMAS COST ENGINE")
print("="*70)

pastas = []
arquivos_py = []
arquivos_xlsx = []
arquivos_db = []

for item in ROOT.rglob("*"):

    if item.is_dir():
        pastas.append(item)

    elif item.suffix == ".py":
        arquivos_py.append(item)

    elif item.suffix in [".xlsx", ".xls"]:
        arquivos_xlsx.append(item)

    elif item.suffix == ".db":
        arquivos_db.append(item)

print(f"\nPastas........: {len(pastas)}")
print(f"Scripts Python: {len(arquivos_py)}")
print(f"Planilhas.....: {len(arquivos_xlsx)}")
print(f"Bancos........: {len(arquivos_db)}")

print("\n--- PYTHON ---")
for f in sorted(arquivos_py):
    print(f)

print("\n--- EXCEL ---")
for f in sorted(arquivos_xlsx):
    print(f)

print("\n--- DATABASE ---")
for f in sorted(arquivos_db):
    print(f)

print("\n" + "="*70)
