import sqlite3

patrimonio = input(
    "Patrimônio: "
).strip()

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    tipologia_encontrada
FROM classificacoes
WHERE patrimonio = ?
ORDER BY id DESC
LIMIT 1
""", (patrimonio,))

registro = cursor.fetchone()

if not registro:

    print("Patrimônio não encontrado.")
    conn.close()
    quit()

tipologia = registro[1]

cursor.execute("""
SELECT
    valor_unitario,
    unidade,
    moeda,
    fonte,
    data_referencia
FROM custos_referencia
WHERE codigo_tipologia = ?
LIMIT 1
""", (tipologia,))

custo = cursor.fetchone()

print()
print("=" * 60)
print(f"Patrimônio : {patrimonio}")
print(f"Tipologia  : {tipologia}")

if custo:

    print(f"Valor      : {custo[0]}")
    print(f"Unidade    : {custo[1]}")
    print(f"Moeda      : {custo[2]}")
    print(f"Fonte      : {custo[3]}")
    print(f"Data Base  : {custo[4]}")

else:

    print()
    print("Nenhum custo encontrado.")

print("=" * 60)

conn.close()
