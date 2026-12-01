from pathlib import Path

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages",
    "dist",
    "build"
]

CORE = []
AUDITORIA = []
TESTES = []
MIGRACOES = []
LEGADO = []
OUTROS = []

for arq in Path(".").rglob("*.py"):

    caminho = str(arq)

    if any(x in caminho for x in IGNORAR):
        continue

    nome = arq.name.lower()

    if nome == "app.py":
        CORE.append(caminho)

    elif "agent" in nome:
        CORE.append(caminho)

    elif "classifier" in nome:
        CORE.append(caminho)

    elif "writer" in nome:
        CORE.append(caminho)

    elif "dashboard" in nome:
        CORE.append(caminho)

    elif nome.startswith("auditoria"):
        AUDITORIA.append(caminho)

    elif nome.startswith("auditar"):
        AUDITORIA.append(caminho)

    elif "maturidade" in nome:
        AUDITORIA.append(caminho)

    elif nome.startswith("test"):
        TESTES.append(caminho)

    elif "migrar" in nome:
        MIGRACOES.append(caminho)

    elif "migracao" in nome:
        MIGRACOES.append(caminho)

    elif any(x in nome for x in [
        "v2",
        "v3",
        "backup",
        "legacy",
        "old"
    ]):
        LEGADO.append(caminho)

    else:
        OUTROS.append(caminho)

print()
print("=" * 80)
print("SPRINT DE ORGANIZAÇÃO V7.0")
print("=" * 80)

print()
print(f"CORE................ {len(CORE)}")
print(f"AUDITORIA........... {len(AUDITORIA)}")
print(f"TESTES.............. {len(TESTES)}")
print(f"MIGRAÇÕES........... {len(MIGRACOES)}")
print(f"LEGADO.............. {len(LEGADO)}")
print(f"OUTROS.............. {len(OUTROS)}")

print()
print("=" * 80)
print("CORE")
print("=" * 80)

for item in sorted(CORE):
    print(item)

print()
print("=" * 80)
print("AUDITORIA")
print("=" * 80)

for item in sorted(AUDITORIA):
    print(item)

print()
print("=" * 80)
print("TESTES")
print("=" * 80)

for item in sorted(TESTES):
    print(item)

print()
print("=" * 80)
print("MIGRAÇÕES")
print("=" * 80)

for item in sorted(MIGRACOES):
    print(item)

print()
print("=" * 80)
print("CANDIDATOS A REVISÃO")
print("=" * 80)

for item in sorted(LEGADO):
    print(item)

print()
print("=" * 80)

with open(
    "reorganizacao_v70.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("DALMAS COST ENGINE - SPRINT V7.0\n")
    f.write("=" * 60 + "\n\n")

    f.write(f"CORE: {len(CORE)}\n")
    f.write(f"AUDITORIA: {len(AUDITORIA)}\n")
    f.write(f"TESTES: {len(TESTES)}\n")
    f.write(f"MIGRACOES: {len(MIGRACOES)}\n")
    f.write(f"LEGADO: {len(LEGADO)}\n")
    f.write(f"OUTROS: {len(OUTROS)}\n")

print()
print("✅ Relatório gerado:")
print("reorganizacao_v70.txt")
print()