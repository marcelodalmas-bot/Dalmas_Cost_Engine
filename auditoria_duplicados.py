from pathlib import Path
from collections import defaultdict
import re

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages",
    "build",
    "dist"
]

grupos = defaultdict(list)

for arq in Path(".").rglob("*.py"):

    caminho = str(arq)

    if any(x in caminho for x in IGNORAR):
        continue

    nome = arq.stem.lower()

    # Remove sufixos comuns
    base = re.sub(
        r"(_v\d+|v\d+|_backup|_old|_legacy)$",
        "",
        nome
    )

    grupos[base].append(caminho)

print()
print("=" * 80)
print("AUDITORIA DE DUPLICADOS - DALMAS COST ENGINE")
print("=" * 80)

duplicados = 0

for grupo, arquivos in sorted(grupos.items()):

    if len(arquivos) > 1:

        duplicados += 1

        print()
        print("-" * 80)
        print(f"GRUPO: {grupo}")
        print("-" * 80)

        for a in sorted(arquivos):
            print(a)

print()
print("=" * 80)
print(f"GRUPOS DUPLICADOS: {duplicados}")
print("=" * 80)

with open(
    "duplicados_v70.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("AUDITORIA DE DUPLICADOS\n")
    f.write("=" * 60 + "\n\n")

    for grupo, arquivos in sorted(grupos.items()):

        if len(arquivos) > 1:

            f.write(f"\nGRUPO: {grupo}\n")

            for a in arquivos:
                f.write(f"  {a}\n")

print()
print("✅ Relatório gerado:")
print("duplicados_v70.txt")
print()