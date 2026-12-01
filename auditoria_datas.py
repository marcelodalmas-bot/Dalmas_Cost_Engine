from pathlib import Path
from datetime import datetime

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages",
    "build",
    "dist"
]

ARQUIVOS = [
    "app/excel/base_testes.py",
    "excel/base_testes.py",

    "agents/exportar_inteligencia_excel.py",
    "agents/exportar_inteligencia_excel_v2.py",
    "agents/exportar_inteligencia_excel_v3.py",

    "exportar_vrn_excel.py",
    "exportar_vrn_excel_v2.py",

    "database/seed_countries.py",
    "seed_countries.py",

    "seed_custos_v2.py",
    "seed_custos_v3.py",

    "seed_palavras_chave.py",
    "seed_palavras_chave_v2.py",
]

print("\n" + "=" * 80)
print("AUDITORIA DE DATAS")
print("=" * 80)

for arquivo in ARQUIVOS:

    p = Path(arquivo)

    if not p.exists():
        continue

    data = datetime.fromtimestamp(
        p.stat().st_mtime
    )

    tamanho = round(
        p.stat().st_size / 1024,
        1
    )

    print(
        f"{arquivo:<50}"
        f"{data:%d/%m/%Y %H:%M:%S}   "
        f"{tamanho:>8} KB"
    )

print("\n" + "=" * 80)