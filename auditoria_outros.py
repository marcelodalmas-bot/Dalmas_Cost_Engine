from pathlib import Path

IGNORAR = [
    ".venv",
    "__pycache__",
    "site-packages",
    "dist",
    "build"
]

def ignorar(caminho):
    return any(x in caminho for x in IGNORAR)

CORE = [
    "agent",
    "classifier",
    "writer",
    "dashboard"
]

print()
print("=" * 80)
print("OUTROS ARQUIVOS")
print("=" * 80)

for arq in Path(".").rglob("*.py"):

    caminho = str(arq)

    if ignorar(caminho):
        continue

    nome = arq.name.lower()

    if (
        nome == "app.py"
        or nome.startswith("auditoria")
        or nome.startswith("auditar")
        or nome.startswith("test")
        or "migrar" in nome
        or "migracao" in nome
        or any(x in nome for x in CORE)
        or any(x in nome for x in [
            "v2",
            "v3",
            "backup"
        ])
    ):
        continue

    print(caminho)

print()
print("=" * 80)
