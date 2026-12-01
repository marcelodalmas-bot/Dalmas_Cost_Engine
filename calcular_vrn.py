import sqlite3

DB = "dalmas.db"

conn = sqlite3.connect(DB)

cursor = conn.cursor()

print()
print("=" * 60)
print("INICIANDO CÁLCULO DE VRN")
print("=" * 60)

# Busca todos os patrimônios

cursor.execute("""
SELECT
    patrimonio,
    tipologia,
    area,
    unidade
FROM patrimonios
ORDER BY patrimonio
""")

patrimonios = cursor.fetchall()

calculados = 0
sem_custo = 0

for patrimonio, tipologia, quantidade, unidade in patrimonios:

    # Ignora revisão manual

    if (
        tipologia is None
        or tipologia == "REVISAO_MANUAL"
    ):

        sem_custo += 1

        print(
            f"Sem custo: {patrimonio} ({tipologia})"
        )

        continue

    # Busca custo

    cursor.execute("""
    SELECT
        valor_unitario
    FROM custos_referencia
    WHERE codigo_tipologia = ?
    LIMIT 1
    """, (tipologia,))

    resultado = cursor.fetchone()

    if not resultado:

        sem_custo += 1

        print(
            f"Sem custo: {patrimonio} ({tipologia})"
        )

        continue

    valor_unitario = resultado[0]

    vrn = quantidade * valor_unitario

    # Remove cálculo anterior

    cursor.execute("""
    DELETE FROM avaliacoes
    WHERE patrimonio = ?
    """, (patrimonio,))

    # Insere novo cálculo

    cursor.execute("""
    INSERT INTO avaliacoes
    (
        patrimonio,
        tipologia,
        quantidade,
        unidade,
        valor_unitario,
        vrn
    )
    VALUES
    (?, ?, ?, ?, ?, ?)
    """,
    (
        patrimonio,
        tipologia,
        quantidade,
        unidade,
        valor_unitario,
        vrn
    ))

    calculados += 1

conn.commit()

# Estatísticas

cursor.execute("""
SELECT COUNT(*)
FROM avaliacoes
""")

total_avaliacoes = cursor.fetchone()[0]

print()
print("=" * 60)
print("CÁLCULO DE VRN CONCLUÍDO")
print("=" * 60)

print(f"Avaliações geradas : {calculados}")
print(f"Sem custo          : {sem_custo}")
print(f"Total na tabela    : {total_avaliacoes}")

conn.close()