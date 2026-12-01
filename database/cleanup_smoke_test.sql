-- =====================================================
-- DALMAS COST ENGINE
-- CLEANUP SMOKE TEST V5
-- =====================================================
-- Remove SOMENTE os dados criados pelo
-- smoke_test_v5.sql
-- =====================================================

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- =====================================================
-- PRECEDENTES GERADOS PELO TESTE
-- =====================================================

DELETE FROM precedentes_tecnicos
WHERE codigo_precedente = 'PREC-1'
   OR codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- FILA HOMOLOGACAO
-- =====================================================

DELETE FROM fila_homologacao
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master = '__SMOKE_TEST_001__'
);

-- =====================================================
-- FORMULARIO APROVACAO
-- =====================================================

DELETE FROM formulario_aprovacao_latam
WHERE aprovacao_id IN
(
    SELECT id
    FROM aprovacao_latam
    WHERE classificacao_id IN
    (
        SELECT id
        FROM registro_classificacao
        WHERE codigo_master = '__SMOKE_TEST_001__'
    )
);

-- =====================================================
-- APROVACAO
-- =====================================================

DELETE FROM aprovacao_latam
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    
);

-- =====================================================
-- CHECKLIST
-- =====================================================

DELETE FROM checklist_classificacao
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master = '__SMOKE_TEST_001__'
);

-- =====================================================
-- EVIDENCIAS
-- =====================================================

DELETE FROM evidencias
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master = '__SMOKE_TEST_001__'
);

-- =====================================================
-- REGISTRO CLASSIFICACAO
-- =====================================================

DELETE FROM registro_classificacao
WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- EQUIVALENCIAS
-- =====================================================

DELETE FROM equivalencias_tipologias
WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- TIPOLOGIAS PAIS
-- =====================================================

DELETE FROM tipologias_pais
WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- TRADUCOES
-- =====================================================

DELETE FROM tipologias_traducao
WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- HISTORICO
-- =====================================================

DELETE FROM historico_tipologias
WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- AUDITORIA
-- =====================================================

DELETE FROM auditoria_taxonomia
WHERE registro_id IN
(
    SELECT id
    FROM tipologias_master
    WHERE codigo_master = '__SMOKE_TEST_001__'
);

-- =====================================================
-- TIPOLOGIA MASTER
-- =====================================================

DELETE FROM tipologias_master
WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- USUARIO TESTE
-- =====================================================

DELETE FROM usuarios
WHERE login = '__SMOKE_ADMIN__';

COMMIT;

-- =====================================================
-- VALIDACAO LIMPEZA
-- =====================================================

SELECT
'RESIDUOS_USUARIO' AS TESTE,
COUNT(*) AS TOTAL
FROM usuarios
WHERE login='__SMOKE_ADMIN__';

SELECT
'RESIDUOS_TIPOLOGIA' AS TESTE,
COUNT(*) AS TOTAL
FROM tipologias_master
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
'RESIDUOS_CLASSIFICACAO' AS TESTE,
COUNT(*) AS TOTAL
FROM registro_classificacao
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
'RESIDUOS_EQUIVALENCIA' AS TESTE,
COUNT(*) AS TOTAL
FROM equivalencias_tipologias
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
'CLEANUP_FINALIZADO' AS STATUS;