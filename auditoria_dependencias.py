from pathlib import Path
import re

RAIZ = Path(".")

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages",
    "build",
    "dist"
]

imports = {}
arquivos = []

print()
print("=" * 80)
print("AUDITORIA DE DEPENDÊNCIAS")
print("=" * 80)

for arquivo in RAIZ.rglob("*.py"):

    caminho = str(arquivo)

    if any(x in caminho for x in IGNORAR):
        continue

    arquivos.append(caminho)

    try:

        texto = arquivo.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        mods = re.findall(
            r"^\s*(?:from|import)\s+([a-zA-Z0-9_\.]+)",
            texto,
            flags=re.MULTILINE
        )

        imports[caminho] = mods

    except Exception:
        pass

print()
print(f"Arquivos Python: {len(arquivos)}")

print()
print("-" * 80)
print("DEPENDÊNCIAS")
print("-" * 80)

for arq, deps in sorted(imports.items()):

    if not deps:
        continue

    print()
    print(arq)

    for dep in deps:
        print(f"   └── {dep}")

print()
print("=" * 80)