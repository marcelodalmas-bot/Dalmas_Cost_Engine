from pathlib import Path

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages"
]

LEGADO = [
    "v2",
    "v3",
    "v4",
    "backup",
    "old",
    "legacy"
]

print()
print("=" * 80)
print("ARQUIVOS CANDIDATOS A REVISÃO")
print("=" * 80)

for arq in Path(".").rglob("*.py"):

    caminho = str(arq).lower()

    if any(x in caminho for x in IGNORAR):
        continue

    nome = arq.name.lower()

    if any(x in nome for x in LEGADO):

        print(arq)