import sqlite3
import sys

from pathlib import Path

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import DATABASE_PATH

# ==================================================
# PASTA DE FOTOS
# ==================================================

PASTA_FOTOS = (
    PROJECT_ROOT / "fotos"
)

# ==================================================
# BANCO
# ==================================================

conn = sqlite3.connect(
    str(DATABASE_PATH)
)

cursor = conn.cursor()

print()
print("=" * 60)
print("INDEXANDO FOTOS")
print("=" * 60)

# ==================================================
# LIMPA TABELA
# ==================================================

cursor.execute(
    "DELETE FROM fotos"
)

conn.commit()

# ==================================================
# VARREDURA
# ==================================================

total_fotos = 0
total_patrimonios = 0

for pasta in sorted(PASTA_FOTOS.iterdir()):

    if not pasta.is_dir():
        continue

    patrimonio = pasta.name

    encontrou_foto = False

    for arquivo in pasta.iterdir():

        if arquivo.suffix.lower() not in [
            ".jpg",
            ".jpeg",
            ".png",
            ".webp"
        ]:
            continue

        caminho_relativo = str(
            arquivo.relative_to(
                PROJECT_ROOT
            )
        )

        cursor.execute(
            """
            INSERT INTO fotos
            (
                patrimonio,
                caminho_arquivo
            )
            VALUES
            (
                ?,
                ?
            )
            """,
            (
                patrimonio,
                caminho_relativo
            )
        )

        encontrou_foto = True
        total_fotos += 1

    if encontrou_foto:

        total_patrimonios += 1

        print(
            f"[OK] {patrimonio}"
        )

conn.commit()

conn.close()

print()
print("=" * 60)
print("INDEXAÇÃO CONCLUÍDA")
print("=" * 60)

print(
    f"Patrimônios Indexados: {total_patrimonios}"
)

print(
    f"Fotos Indexadas: {total_fotos}"
)

print("=" * 60)
