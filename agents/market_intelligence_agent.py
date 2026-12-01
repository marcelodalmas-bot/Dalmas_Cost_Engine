import sqlite3
from pathlib import Path

# =====================================================
# CONFIGURACAO
# =====================================================

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

DB = BASE_DIR / "dalmas_v4.db"

# =====================================================
# INICIO
# =====================================================

print()
print("=" * 60)
print("MARKET INTELLIGENCE AGENT")
print("=" * 60)

conn = sqlite3.connect(str(DB))
cur = conn.cursor()

# =====================================================
# ATIVOS
# =====================================================

cur.execute("""
SELECT
    patrimonio,
    tipologia,
    classe_tecnica
FROM inteligencia_custos_v4
ORDER BY patrimonio
""")

ativos = cur.fetchall()

print()
print(f"Ativos Encontrados: {len(ativos)}")
print()

for patrimonio, tipologia, classe_tecnica in ativos:

    print(
        f"[{patrimonio}] {tipologia}"
    )

# =====================================================
# TIPOLOGIAS UNICAS
# =====================================================

cur.execute("""
SELECT DISTINCT
    tipologia
FROM inteligencia_custos_v4
WHERE tipologia IS NOT NULL
ORDER BY tipologia
""")

tipologias = cur.fetchall()

print()
print("=" * 60)
print("TIPOLOGIAS ENCONTRADAS")
print("=" * 60)

for (tipologia,) in tipologias:

    print(tipologia)

print()
print(
    f"Total de Tipologias: {len(tipologias)}"
)

# =====================================================
# ESTATISTICAS POR TIPOLOGIA
# =====================================================

print()
print("=" * 60)
print("DISTRIBUICAO POR TIPOLOGIA")
print("=" * 60)

cur.execute("""
SELECT
    tipologia,
    COUNT(*)
FROM inteligencia_custos_v4
GROUP BY tipologia
ORDER BY COUNT(*) DESC,
         tipologia
""")

estatisticas = cur.fetchall()

for tipologia, quantidade in estatisticas:

    print(
        f"{tipologia:<20} {quantidade:>3}"
    )

# =====================================================
# TOP CONFIANCA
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
ORDER BY confianca DESC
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
print("ATIVOS COM MENOR CONFIANCA")
print("=" * 60)

cur.execute("""
SELECT
    patrimonio,
    tipologia,
    confianca
FROM inteligencia_custos_v4
ORDER BY confianca ASC
LIMIT 10
""")

for patrimonio, tipologia, confianca in cur.fetchall():

    print(
        f"{patrimonio} | "
        f"{tipologia:<15} | "
        f"{confianca:.2f}"
    )

# =====================================================
# RESUMO EXECUTIVO
# =====================================================

cur.execute("""
SELECT
    COUNT(*),
    ROUND(AVG(confianca),2),
    ROUND(MIN(confianca),2),
    ROUND(MAX(confianca),2)
FROM inteligencia_custos_v4
""")

(
    total,
    media_confianca,
    min_confianca,
    max_confianca
) = cur.fetchone()

print()
print("=" * 60)
print("RESUMO EXECUTIVO")
print("=" * 60)

print(f"Ativos...............: {total}")
print(f"Tipologias...........: {len(tipologias)}")
print(f"Confiança Média......: {media_confianca}")
print(f"Menor Confiança......: {min_confianca}")
print(f"Maior Confiança......: {max_confianca}")

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)