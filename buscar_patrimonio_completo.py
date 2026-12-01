import sqlite3

DB = "dalmas.db"

patrimonio = input(
    "Digite o patrimônio: "
).strip()

conn = sqlite3.connect(DB)

cursor = conn.cursor()

print()
print("=" * 70)
print(f"PATRIMÔNIO: {patrimonio}")
print("=" * 70)

# FOTOS

cursor.execute(
    """
    SELECT
        tipo_foto,
        caminho_arquivo,
        tamanho_bytes
    FROM fotos
    WHERE patrimonio = ?
    ORDER BY tipo_foto
    """,
    (patrimonio,)
)

fotos = cursor.fetchall()

print()
print("FOTOS")

if fotos:

    print(f"Quantidade: {len(fotos)}")

    for foto in fotos:

        print(
            f"{foto[0]} -> {foto[1]}"
        )

else:

    print("Nenhuma foto encontrada.")

# CLASSIFICAÇÕES

cursor.execute(
    """
    SELECT
        descricao_original,
        palavra_encontrada,
        tipologia_encontrada,
        confianca,
        data_classificacao
    FROM classificacoes
    WHERE patrimonio = ?
    ORDER BY id DESC
    """,
    (patrimonio,)
)

classificacoes = cursor.fetchall()

print()
print("CLASSIFICAÇÕES")

if classificacoes:

    for item in classificacoes:

        print()
        print(
            f"Descrição: {item[0]}"
        )

        print(
            f"Palavra-chave: {item[1]}"
        )

        print(
            f"Tipologia: {item[2]}"
        )

        print(
            f"Confiança: {item[3]}"
        )

        print(
            f"Data: {item[4]}"
        )

else:

    print(
        "Nenhuma classificação encontrada."
    )

conn.close()

print()
print("=" * 70)
print("FIM DA CONSULTA")
print("=" * 70)