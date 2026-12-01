import sqlite3

conn = sqlite3.connect("dalmas.db")
cur = conn.cursor()

print()
print("=" * 80)
print("AUDITORIA DE COBERTURA POR PAÍS - DALMAS COST ENGINE")
print("=" * 80)

cur.execute("""
SELECT
    codigo,
    nome,
    moeda
FROM paises
ORDER BY codigo
""")

paises = cur.fetchall()

total_paises = len(paises)
paises_cobertos = 0

for pais_codigo, nome, moeda in paises:

    cur.execute("""
        SELECT COUNT(*)
        FROM tipologias_pais
        WHERE pais_codigo = ?
    """, (pais_codigo,))

    qtd_tipologias = cur.fetchone()[0]

    status = "✅ COBERTO" if qtd_tipologias > 0 else "❌ SEM COBERTURA"

    if qtd_tipologias > 0:
        paises_cobertos += 1

    print(
        f"{pais_codigo:<3} "
        f"{nome:<15} "
        f"{moeda:<5} "
        f"{qtd_tipologias:>5} tipologias "
        f"{status}"
    )

print()
print("-" * 80)

percentual = round(
    (paises_cobertos / total_paises) * 100,
    1
)

print(f"Países cadastrados : {total_paises}")
print(f"Países cobertos    : {paises_cobertos}")
print(f"Cobertura Global   : {percentual}%")

print("-" * 80)

print()
print("PRIORIDADE LATAM")

for pais_codigo, nome, moeda in paises:

    if pais_codigo in ["BR", "PE", "EC", "BO"]:

        cur.execute("""
            SELECT COUNT(*)
            FROM tipologias_pais
            WHERE pais_codigo = ?
        """, (pais_codigo,))

        qtd = cur.fetchone()[0]

        if qtd == 0:

            print(
                f"⚠️ POPULAR AGORA -> "
                f"{pais_codigo} - {nome}"
            )

conn.close()

print()
print("=" * 80)