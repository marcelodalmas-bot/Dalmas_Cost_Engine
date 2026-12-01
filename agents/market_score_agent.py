import sqlite3
from pathlib import Path

# =====================================================
# CONFIGURACAO
# =====================================================

DB = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "dalmas_v4.db"
)

# =====================================================
# SCORE MERCADO
# =====================================================

def calcular_score(diferenca_percentual):

    diferenca_percentual = abs(diferenca_percentual)

    if diferenca_percentual <= 10:
        return 100

    if diferenca_percentual <= 20:
        return 80

    if diferenca_percentual <= 30:
        return 60

    return 40


# =====================================================
# CONEXAO
# =====================================================

conn = sqlite3.connect(str(DB))
cur = conn.cursor()

print()
print("=" * 60)
print("MARKET SCORE AGENT")
print("=" * 60)

# =====================================================
# REGISTROS ELEGIVEIS
# =====================================================

cur.execute("""
SELECT
    i.id,
    i.patrimonio,
    i.tipologia,
    i.custo_sugerido,
    b.preco_medio
FROM inteligencia_custos_v4 i
INNER JOIN benchmark_mercado b
       ON b.tipologia = i.tipologia
      AND b.pais = i.pais
WHERE i.custo_sugerido IS NOT NULL
ORDER BY i.patrimonio
""")

registros = cur.fetchall()

print()
print(f"Registros elegiveis: {len(registros)}")
print()

atualizados = 0

# =====================================================
# PROCESSAMENTO
# =====================================================

for registro in registros:

    (
        registro_id,
        patrimonio,
        tipologia,
        custo_sugerido,
        preco_mercado
    ) = registro

    if custo_sugerido is None:
        continue

    if custo_sugerido == 0:
        continue

    diferenca = (
        (
            preco_mercado - custo_sugerido
        )
        / custo_sugerido
    ) * 100

    score_mercado = calcular_score(
        diferenca
    )

    cur.execute("""
    UPDATE inteligencia_custos_v4
    SET
        preco_mercado = ?,
        diferenca_mercado = ?,
        score_mercado = ?
    WHERE id = ?
    """,
    (
        preco_mercado,
        diferenca,
        score_mercado,
        registro_id
    ))

    print(
        f"{patrimonio} | "
        f"{tipologia:<10} | "
        f"Custo={custo_sugerido:.2f} | "
        f"Mercado={preco_mercado:.2f} | "
        f"Dif={diferenca:.2f}% | "
        f"Score={score_mercado}"
    )

    atualizados += 1

# =====================================================
# COMMIT
# =====================================================

conn.commit()

# =====================================================
# ESTATISTICAS
# =====================================================

cur.execute("""
SELECT
    ROUND(AVG(score_mercado),2)
FROM inteligencia_custos_v4
WHERE score_mercado IS NOT NULL
""")

media_score = cur.fetchone()[0]

cur.execute("""
SELECT
    COUNT(*)
FROM inteligencia_custos_v4
WHERE score_mercado > 0
""")

ativos_com_score = cur.fetchone()[0]

# =====================================================
# RESUMO
# =====================================================

print()
print("=" * 60)
print("RESUMO")
print("=" * 60)

print(f"Registros Atualizados : {atualizados}")
print(f"Ativos com Score      : {ativos_com_score}")
print(f"Score Mercado Medio   : {media_score}")

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)