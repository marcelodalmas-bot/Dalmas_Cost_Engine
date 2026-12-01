# descobrir_main.py

from pathlib import Path

arquivos = []

for arq in Path(".").rglob("*.py"):

    try:
        txt = arq.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        if "__main__" in txt:
            arquivos.append(arq)

    except:
        pass

print("\nARQUIVOS COM MAIN\n")

for a in arquivos:
    print(a)