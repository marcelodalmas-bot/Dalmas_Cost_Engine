import sqlite3
from pathlib import Path

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

ORIGEM = BASE_DIR / "dalmas.db"
DESTINO = BASE_DIR / "dalmas_v4.db"

print()
print("=" * 60)
print("MIGRANDO V3 PARA V4")
print("=" * 60)

print("ORIGEM:", ORIGEM)
print("DESTINO:", DESTINO)

origem = sqlite3.connect(str(ORIGEM))
destino = sqlite3.connect(str(DESTINO))

cur_v3 = origem.cursor()
cur_v4 = destino.cursor()

# =====================================================
# PATRIMONIOS
# =====================================================

cur_v3.execute("""
SELECT
    patrimonio,
    tipologia,
    classe_tecnica
FROM inteligencia_custos
""")

registros = cur_v3.fetchall()

migrados = 0

for patrimonio, tipologia, classe_tecnica in registros:

    cur_v4.execute("""
    INSERT OR IGNORE INTO patrimonios
    (
        patrimonio,
        descricao,
        tipologia,
        classe_tecnica,
        pais,
        moeda_local
    )
    VALUES
    (
        ?, ?, ?, ?, ?, ?
    )
    """,
    (
        patrimonio,
        tipologia or "ATIVO",
        tipologia,
        classe_tecnica,
        "BR",
        "BRL"
    ))

    migrados += 1

print(f"Patrimonios: {migrados}")

# =====================================================
# FOTOS
# =====================================================

cur_v3.execute("""
SELECT
    patrimonio,
    caminho_arquivo
FROM fotos
""")

fotos = cur_v3.fetchall()

total_fotos = 0

for patrimonio, caminho in fotos:

    cur_v4.execute("""
    INSERT INTO fotos
    (
        patrimonio,
        caminho_arquivo
    )
    VALUES
    (
        ?, ?
    )
    """,
    (
        patrimonio,
        caminho
    ))

    total_fotos += 1

print(f"Fotos: {total_fotos}")

# =====================================================
# INTELIGENCIA V4
# =====================================================

cur_v3.execute("""
SELECT
    patrimonio,
    tipologia,
    classe_tecnica,
    custo_min,
    custo_max,
    custo_sugerido,
    confianca,
    fonte_principal,
    score_texto,
    score_norma,
    score_visual,
    foto_encontrada,
    classe_visual,
    caminho_foto,
    modelo_visual,
    validacao_visual
FROM inteligencia_custos
""")

registros = cur_v3.fetchall()

total_inteligencia = 0

for row in registros:

    (
        patrimonio,
        tipologia,
        classe_tecnica,
        custo_min,
        custo_max,
        custo_sugerido,
        confianca,
        fonte_principal,
        score_texto,
        score_norma,
        score_visual,
        foto_encontrada,
        classe_visual,
        caminho_foto,
        modelo_visual,
        validacao_visual,
    ) = row

    cur_v4.execute("""
    INSERT INTO inteligencia_custos_v4
    (
        patrimonio,
        pais,
        moeda,
        tipologia,
        classe_tecnica,
        custo_min,
        custo_max,
        custo_sugerido,
        fonte_principal,
        score_texto,
        score_norma,
        score_visual,
        confianca,
        foto_encontrada,
        classe_visual,
        caminho_foto,
        modelo_visual,
        validacao_visual
    )
    VALUES
    (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
    )
    """,
    (
        patrimonio,
        "BR",
        "BRL",
        tipologia,
        classe_tecnica,
        custo_min,
        custo_max,
        custo_sugerido,
        fonte_principal,
        score_texto,
        score_norma,
        score_visual,
        confianca,
        foto_encontrada,
        classe_visual,
        caminho_foto,
        modelo_visual,
        validacao_visual
    ))

    total_inteligencia += 1

print(f"Inteligencia: {total_inteligencia}")

destino.commit()

origem.close()
destino.close()

print()
print("=" * 60)
print("MIGRACAO CONCLUIDA")
print("=" * 60)