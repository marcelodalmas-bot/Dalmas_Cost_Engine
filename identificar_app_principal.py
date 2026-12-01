# identificar_app_principal.py

from pathlib import Path

candidatos = [
    "app.py",
    "app/excel/main.py"
]

for arq in candidatos:

    p = Path(arq)

    if p.exists():

        print()
        print("=" * 60)
        print(f"ARQUIVO: {arq}")
        print("=" * 60)

        linhas = (
            p.read_text(
                encoding="utf-8",
                errors="ignore"
            )
            .splitlines()
        )

        for i, linha in enumerate(linhas[:80], start=1):
            print(f"{i:03d}: {linha}")