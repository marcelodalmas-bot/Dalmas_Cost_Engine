import sqlite3

patrimonio = input(
    "Patrimônio: "
).strip()

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    tipologia,
    quantidade,
    unidade,
    valor_unitario,
    vrn
FROM avaliacoes
WHERE patrimonio = ?
""", (patrimonio,))

registro = cursor.fetchone()

if registro:

    print()
    print("=" * 60)
    print(f"Patrimônio     : {registro[0]}")
    print(f"Tipologia      : {registro[1]}")
    print(f"Quantidade     : {registro[2]}")
    print(f"Unidade        : {registro[3]}")
    print(f"Valor Unitário : {registro[4]}")
    print(f"VRN            : {registro[5]:,.2f}")
    print("=" * 60)

else:

    print()
    print("Nenhum VRN encontrado.")

conn.close()