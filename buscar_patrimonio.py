import sqlite3

DB = "dalmas.db"

patrimonio = input(
    "Patrimônio: "
).strip()

conn = sqlite3.connect(DB)

cursor = conn.cursor()

print()
print("=" * 60)
print(f"PATRIMÔNIO: {patrimonio}")
print("=" * 60)

cursor.execute(
    """
    SELECT
        patrimonio,
        tipo_foto,
        caminho_arquivo
    FROM fotos
    WHERE patrimonio = ?
    ORDER BY tipo_foto
    """,
    (patrimonio,)
)

fotos = cursor.fetchall()

if not fotos:

    print("Nenhuma foto encontrada.")

else:

    print()

    print(f"Fotos encontradas: {len(fotos)}")
    print()

    for foto in fotos:

        print(
            f"{foto[1]} -> {foto[2]}"
        )

conn.close()