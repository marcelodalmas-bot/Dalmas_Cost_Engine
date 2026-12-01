from pathlib import Path

ROOT = Path(".")

PALAVRAS_CORE = [
    "app.py",
    "classifier",
    "cost",
    "engine",
    "database",
    "excel",
    "writer",
    "dashboard",
]

PALAVRAS_TESTE = [
    "test_",
    "teste",
    "validar",
    "auditoria",
    "diagnosticar"
]

PALAVRAS_LEGADO = [
    "v2",
    "v3",
    "backup",
    "old",
    "legacy"
]

print("\n" + "=" * 80)
print("AUDITORIA DE ARQUIVOS")
print("=" * 80)

core = []
testes = []
legado = []
outros = []

for arq in Path(".").rglob("*.py"):

    nome = arq.name.lower()

    if any(x in nome for x in PALAVRAS_CORE):
        core.append(arq)

    elif any(x in nome for x in PALAVRAS_TESTE):
        testes.append(arq)

    elif any(x in nome for x in PALAVRAS_LEGADO):
        legado.append(arq)

    else:
        outros.append(arq)

print(f"\nCORE.............: {len(core)}")
print(f"TESTES...........: {len(testes)}")
print(f"LEGADO...........: {len(legado)}")
print(f"OUTROS...........: {len(outros)}")

print("\nARQUIVOS LEGADOS POSSÍVEIS\n")

for item in sorted(legado):
    print(item)