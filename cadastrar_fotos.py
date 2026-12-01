import sqlite3
import hashlib
from pathlib import Path

DB = "dalmas.db"

PASTA_FOTOS = Path("fotos")


def gerar_hash(arquivo):

    sha = hashlib.sha256()

    with open(arquivo, "rb") as f:

        while True:

            bloco = f.read(4096)

            if not bloco:
                break

            sha.update(bloco)

    return sha.hexdigest()


conn = sqlite3.connect(DB)

cursor = conn.cursor()

contador_novas = 0
contador_existentes = 0

if not PASTA_FOTOS.exists():

    print("Pasta 'fotos' não encontrada.")
    conn.close()
    exit()

for pasta in PASTA_FOTOS.iterdir():

    if not pasta.is_dir():
        continue

    patrimonio = pasta.name

    for foto in pasta.glob("*.*"):

        hash_arquivo = gerar_hash(foto)

        tamanho = foto.stat().st_size

        tipo = "GERAL"

        nome = foto.name.lower()

        if "externa" in nome:
            tipo = "EXTERNA"

        elif "interna" in nome:
            tipo = "INTERNA"

        # Verifica duplicidade pelo hash

        cursor.execute(
            """
            SELECT id
            FROM fotos
            WHERE hash_arquivo = ?
            """,
            (hash_arquivo,)
        )

        existe = cursor.fetchone()

        if existe:

            contador_existentes += 1

            print(
                f"Já cadastrada: {foto.name}"
            )

            continue

        cursor.execute(
            """
            INSERT INTO fotos
            (
                patrimonio,
                tipo_foto,
                caminho_arquivo,
                hash_arquivo,
                tamanho_bytes
            )
            VALUES
            (?, ?, ?, ?, ?)
            """,
            (
                patrimonio,
                tipo,
                str(foto),
                hash_arquivo,
                tamanho
            )
        )

        contador_novas += 1

        print(
            f"Cadastrada: {foto.name}"
        )

conn.commit()

conn.close()

print()
print(f"Novas fotos: {contador_novas}")
print(f"Já existentes: {contador_existentes}")