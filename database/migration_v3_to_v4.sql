-- =====================================================
-- MIGRATION V3 -> V4
-- DALMAS COST ENGINE
-- =====================================================

BEGIN TRANSACTION;

-- =====================================================
-- CARGA PATRIMONIOS
-- =====================================================

INSERT OR IGNORE INTO patrimonios
(
    patrimonio,
    descricao,
    tipologia,
    classe_tecnica,
    pais,
    moeda_local
)
SELECT
    patrimonio,
    descricao,
    tipologia,
    tipologia,
    'BR',
    'BRL'
FROM staging_inteligencia_custos;

-- =====================================================
-- CARGA FOTOS
-- =====================================================

INSERT OR IGNORE INTO fotos
(
    patrimonio,
    caminho_arquivo
)
SELECT
    patrimonio,
    caminho_arquivo
FROM staging_fotos;

-- =====================================================
-- CARGA INTELIGENCIA V4
-- =====================================================

INSERT INTO inteligencia_custos_v4
(
    patrimonio,
    pais,
    moeda,
    tipologia,
    classe_tecnica,
    custo_sugerido,
    score_texto,
    score_norma,
    score_visual,
    confianca,
    foto_encontrada,
    caminho_foto
)
SELECT
    patrimonio,
    'BR',
    'BRL',
    tipologia,
    tipologia,
    custo_sugerido,
    score_texto,
    score_norma,
    score_visual,
    confianca,
    foto_encontrada,
    caminho_foto
FROM staging_inteligencia_custos;

COMMIT;