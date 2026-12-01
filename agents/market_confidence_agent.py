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
# FUNCOES
# =====================================================

def media_segura(valores):
    validos = []

    for valor in valores:

        if valor is None:
            continue

        validos.append(float(valor))

    if not validos:
        return 0.0

    return round(
        sum(validos) / len(validos),
        2
    )

# =====================================================
# CONEXAO
# =====================================================

conn = sqlite3.connect(str(DB))
cur = conn.cursor()

print()
print("=" * 60)
print("MARKET CONFIDENCE AGENT")
print("=" * 60)

# =====================================================
# LEITURA
# =====================================================

cur.execute("""
SELECT
    id,
    patrimonio,
    tipologia,
    score_texto,
    score_norma,
    score_visual,
    score_mercado
FROM inteligencia_custos_v4
ORDER BY patrimonio
""")

registros = cur.fetchall()

print()
print(f"Registros encontrados: {len(registros)}")
print()

atualizados = 0

# =====================================================
# RECALCULO
# =====================================================

for registro in registros:

    (
        registro_id,
        patrimonio,
        tipologia,
        score_texto,
        score_norma,
        score_visual,
        score_mercado
    ) = registro

    nova_confianca = media_segura(
        [
            score_texto,
            score_norma,
            score_visual,
            score_mercado
        ]
    )

    cur.execute("""
    UPDATE inteligencia_custos_v4
    SET confianca = ?
    WHERE id = ?
    """,
    (
        nova_confianca,
        registro_id
    ))

    print(
        f"{patrimonio} | "
        f"{tipologia:<15} | "
        f"Confianca={nova_confianca:.2f}"
    )

    atualizados += 1

conn.commit()

# =====================================================
# ESTATISTICAS
# =====================================================

cur.execute("""
SELECT
    ROUND(AVG(confianca),2),
    ROUND(MIN(confianca),2),
    ROUND(MAX(confianca),2)
FROM inteligencia_custos_v4
""")

resultado = cur.fetchone()

media_conf = resultado[0]
min_conf = resultado[1]
max_conf = resultado[2]

cur.execute("""
SELECT COUNT(*)
FROM inteligencia_custos_v4
WHERE score_mercado > 0
""")

ativos_com_market = cur.fetchone()[0]

cur.execute("""
SELECT COUNT(*)
FROM inteligencia_custos_v4
WHERE score_mercado = 0
""")

ativos_sem_market = cur.fetchone()[0]

# =====================================================
# RESUMO
# =====================================================

print()
print("=" * 60)
print("RESUMO")
print("=" * 60)

print(f"Registros Atualizados : {atualizados}")
print(f"Ativos com MarketScore: {ativos_com_market}")
print(f"Ativos sem MarketScore: {ativos_sem_market}")
print(f"Confianca Media       : {media_conf}")
print(f"Confianca Minima      : {min_conf}")
print(f"Confianca Maxima      : {max_conf}")

# =====================================================
# TOP 10
# =====================================================

print()
print("=" * 60)
print("TOP 10 CONFIANCA")
print("=" * 60)

cur.execute("""
SELECT
    patrimonio,
    tipologia,
    confianca
FROM inteligencia_custos_v4
ORDER BY confianca DESC,
         patrimonio
LIMIT 10
""")

for patrimonio, tipologia, confianca in cur.fetchall():

    print(
        f"{patrimonio} | "
        f"{tipologia:<15} | "
        f"{confianca:.2f}"
    )

# =====================================================
# BAIXA CONFIANCA
# =====================================================

print()
print("=" * 60)
print("TOP 10 MENORES CONFIANCAS")
print("=" * 60)

cur.execute("""
SELECT
    patrimonio,
    tipologia,
    confianca
FROM inteligencia_custos_v4
ORDER BY confianca ASC,
         patrimonio
LIMIT 10
""")

for patrimonio, tipologia, confianca in cur.fetchall():

    print(
        f"{patrimonio} | "
        f"{tipologia:<15} | "
        f"{confianca:.2f}"
    )

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)