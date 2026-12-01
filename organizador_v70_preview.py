from pathlib import Path

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages",
    "build",
    "dist"
]

AUDITORIA = []
TESTES = []
MIGRACOES = []
LEGADO = []
CORE = []
SUPORTE = []

for arq in Path(".").rglob("*.py"):

    caminho = str(arq)

    if any(x in caminho for x in IGNORAR):
        continue

    nome = arq.name.lower()

    # CORE
    if (
        nome == "app.py"
        or "agent" in nome
        or "classifier" in nome
        or "dashboard" in nome
        or "writer" in nome
    ):
        CORE.append(caminho)
        continue

    # AUDITORIA
    if (
        nome.startswith("auditoria")
        or nome.startswith("auditar")
        or "maturidade" in nome
    ):
        AUDITORIA.append(caminho)
        continue

    # TESTES
    if nome.startswith("test"):
        TESTES.append(caminho)
        continue

    # MIGRAÇÕES
    if (
        "migrar" in nome
        or "migracao" in nome
    ):
        MIGRACOES.append(caminho)
        continue

    # LEGADO
    if any(x in nome for x in [
        "v2",
        "v3",
        "backup",
        "old",
        "legacy"
    ]):
        LEGADO.append(caminho)
        continue

    # SUPORTE
    SUPORTE.append(caminho)

print()
print("=" * 80)
print("PLANO DE REORGANIZAÇÃO - DALMAS COST ENGINE V7.0")
print("=" * 80)

print("\nMOVER PARA tools/auditoria\n")

for item in sorted(AUDITORIA):
    print(f"  {item}")

print("\nMOVER PARA tests\n")

for item in sorted(TESTES):
    print(f"  {item}")

print("\nMOVER PARA tools/migration\n")

for item in sorted(MIGRACOES):
    print(f"  {item}")

print("\nREVISAR ANTES DE REMOVER\n")

for item in sorted(LEGADO):
    print(f"  {item}")

print("\nMANTER EM PRODUÇÃO (CORE)\n")

for item in sorted(CORE):
    print(f"  {item}")

print("\nMANTER EM PRODUÇÃO (SUPORTE)\n")

for item in sorted(SUPORTE):
    print(f"  {item}")

print()
print("=" * 80)

with open(
    "plano_reorganizacao_v70.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("DALMAS COST ENGINE - V7.0\n")
    f.write("=" * 60 + "\n\n")

    f.write(f"CORE: {len(CORE)}\n")
    f.write(f"SUPORTE: {len(SUPORTE)}\n")
    f.write(f"AUDITORIA: {len(AUDITORIA)}\n")
    f.write(f"TESTES: {len(TESTES)}\n")
    f.write(f"MIGRACOES: {len(MIGRACOES)}\n")
    f.write(f"LEGADO: {len(LEGADO)}\n")

print()
print("✅ Arquivo gerado:")
print("plano_reorganizacao_v70.txt")
print()
print("⚠️ Nenhum arquivo foi movido.")
print("⚠️ Nenhum arquivo foi apagado.")
print()