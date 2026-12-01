DROP TABLE IF EXISTS temp_smoke_run;

CREATE TEMP TABLE temp_smoke_run
(
    run_id TEXT
);

INSERT INTO temp_smoke_run
VALUES
(
    'SMOKE_' || strftime('%Y%m%d%H%M%S','now')
);

CREATE TEMP TABLE smoke_control
(
    cleanup INTEGER
);

INSERT INTO smoke_control
VALUES (1);


-- =====================================================
-- DALMAS COST ENGINE
-- SMOKE TEST V5
-- =====================================================

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- =====================================================
-- 01 - USUARIO TESTE
-- =====================================================

INSERT INTO usuarios
(
    login,
    nome,
    email,
    perfil
)
VALUES
(
    '__SMOKE_ADMIN__',
    'Smoke Test Admin',
    'smoke@dalmas.local',
    'ADMIN'
);

-- =====================================================
-- 02 - TIPOLOGIA MASTER TESTE
-- =====================================================

INSERT INTO tipologias_master
(
    codigo_master,
    tipologia_master,
    categoria_codigo,
    escopo_codigo,
    unidade_padrao,
    nivel_complexidade,
    criado_por
)
VALUES
(
    '__SMOKE_TEST_001__',
    'Tipologia Teste',
    'EDIFICACOES',
    'EDIFICACAO',
    'm2',
    'BAIXA',
    (
        SELECT id
        FROM usuarios
        WHERE login = '__SMOKE_ADMIN__'
    )
);
-- =====================================================
-- 03 - TRADUCOES
-- =====================================================

INSERT INTO tipologias_traducao
(
    codigo_master,
    idioma,
    descricao
)
VALUES
(
    '__SMOKE_TEST_001__',
    'PT',
    'Tipologia Teste'
);

INSERT INTO tipologias_traducao
(
    codigo_master,
    idioma,
    descricao
)
VALUES
(
    '__SMOKE_TEST_001__',
    'ES',
    'Tipologia Prueba'
);

INSERT INTO tipologias_traducao
(
    codigo_master,
    idioma,
    descricao
)
VALUES
(
    '__SMOKE_TEST_001__',
    'EN',
    'Test Typology'
);

-- =====================================================
-- 04 - TIPOLOGIA PAIS
-- =====================================================

INSERT INTO tipologias_pais
(
    pais_codigo,
    codigo_master,
    descricao_local,
    idioma
)
VALUES
(
    'BR',
    '__SMOKE_TEST_001__',
    'Predio Teste',
    'PT'
);

-- =====================================================
-- 05 - EQUIVALENCIA
-- =====================================================

INSERT INTO equivalencias_tipologias
(
    pais_codigo,
    descricao_local,
    codigo_master,
    hash_registro,
    confianca,
    status_codigo
)
VALUES
(
    'BR',
    'PREDIO TESTE',
    '__SMOKE_TEST_001__',
    'BR|PREDIO TESTE|__SMOKE_TEST_001__',
    1.0,
    'APROVADO'
);

-- =====================================================
-- 06 - REGISTRO CLASSIFICACAO
-- =====================================================

INSERT INTO registro_classificacao
(
    analista_id,
    pais_codigo,
    descricao_original,
    evidencia_descricao,
    evidencia_contexto,
    escopo_codigo,
    codigo_master,
    confianca,
    status_codigo,
    regra_aplicada
)
VALUES
(
    (
        SELECT id
        FROM usuarios
        WHERE login = '__SMOKE_ADMIN__'
    ),

    'BR',

    'PREDIO TESTE',

    'PREDIO',

    'Edificacao utilizada para teste',

    'EDIFICACAO',

    '__SMOKE_TEST_001__',

    1.0,

    'APROVADO',

    'LATAM-001'
);
-- =====================================================
-- 07 - EVIDENCIA
-- =====================================================

INSERT INTO evidencias
(
    classificacao_id,
    tipo_evidencia,
    titulo,
    descricao
)
VALUES
(
    (
        SELECT MAX(id)
        FROM registro_classificacao
        WHERE codigo_master = '__SMOKE_TEST_001__'
    ),
    'DOCUMENTO',
    'Documento Teste',
    'Documento utilizado para validacao'
);

-- =====================================================
-- 08 - CHECKLIST
-- =====================================================

INSERT INTO checklist_classificacao
(
    classificacao_id,
    e_imovel,
    e_benfeitoria,
    e_infraestrutura,
    e_equipamento,
    e_instalacao_permanente,
    conforme_latam001
)
VALUES
(
    (
        SELECT MAX(id)
        FROM registro_classificacao
        WHERE codigo_master = '__SMOKE_TEST_001__'
    ),

    1,
    0,
    0,
    0,
    1,
    1
);


-- =====================================================
-- 09 - APROVACAO
-- =====================================================

INSERT INTO aprovacao_latam
(
    classificacao_id,
    revisor_id,
    resultado_revisao,
    parecer_revisao,
    homologador_id,
    status_final,
    decisao_final
)
VALUES
(
    (
        SELECT MAX(id)
        FROM registro_classificacao
        WHERE codigo_master = '__SMOKE_TEST_001__'
    ),

    (
        SELECT id
        FROM usuarios
        WHERE login = '__SMOKE_ADMIN__'
    ),

    'APROVADO',

    'Teste smoke aprovado',

    (
        SELECT id
        FROM usuarios
        WHERE login = '__SMOKE_ADMIN__'
    ),

    'EM_ANALISE',

    'Aguardando homologacao'
);

-- =====================================================
-- 10 - DISPARAR TRIGGER AUDITORIA
-- =====================================================

UPDATE tipologias_master

SET
    tipologia_master = 'Tipologia Teste Atualizada',

    atualizado_por =
    (
        SELECT id
        FROM usuarios
        WHERE login = '__SMOKE_ADMIN__'
    ),

    atualizado_em = CURRENT_TIMESTAMP

WHERE codigo_master = '__SMOKE_TEST_001__';

-- =====================================================
-- 11 - DISPARAR PRECEDENTE
-- =====================================================

UPDATE aprovacao_latam

SET
    status_final = 'HOMOLOGADO',

    data_homologacao = CURRENT_TIMESTAMP,

    homologador_id =
    (
        SELECT id
        FROM usuarios
        WHERE login = '__SMOKE_ADMIN__'
    ),

    decisao_final = 'Classificacao homologada'

WHERE id =
(
    SELECT MAX(id)
    FROM aprovacao_latam
    WHERE classificacao_id IN
    (
        SELECT id
        FROM registro_classificacao
        WHERE codigo_master = '__SMOKE_TEST_001__'
    )
);

-- =====================================================
-- 12 - TESTE DE DUPLICIDADE DE PRECEDENTE
-- =====================================================

UPDATE aprovacao_latam

SET
    decisao_final = 'Homologacao atualizada'

WHERE id =
(
    SELECT MAX(a.id)
    FROM aprovacao_latam a
    INNER JOIN registro_classificacao rc
        ON rc.id = a.classificacao_id
    WHERE rc.codigo_master = '__SMOKE_TEST_001__'
);

-- =====================================================
-- VALIDACOES
-- =====================================================

SELECT
    'VALIDACAO_USUARIO' AS TESTE,
    COUNT(*) AS RESULTADO
FROM usuarios
WHERE login='__SMOKE_ADMIN__';

SELECT
    'VALIDACAO_TIPOLOGIA' AS TESTE,
    COUNT(*) AS RESULTADO
FROM tipologias_master
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_TRADUCOES' AS TESTE,
    COUNT(*) AS RESULTADO
FROM tipologias_traducao
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_TIPOLOGIA_PAIS' AS TESTE,
    COUNT(*) AS RESULTADO
FROM tipologias_pais
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_EQUIVALENCIA' AS TESTE,
    COUNT(*) AS RESULTADO
FROM equivalencias_tipologias
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_CLASSIFICACAO' AS TESTE,
    COUNT(*) AS RESULTADO
FROM registro_classificacao
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_EVIDENCIA' AS TESTE,
    COUNT(*) AS RESULTADO
FROM evidencias
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

SELECT
    'VALIDACAO_CHECKLIST' AS TESTE,
    COUNT(*) AS RESULTADO
FROM checklist_classificacao
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

SELECT
    'VALIDACAO_APROVACAO' AS TESTE,
    COUNT(*) AS RESULTADO
FROM aprovacao_latam
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

SELECT
    'VALIDACAO_AUDITORIA' AS TESTE,
    COUNT(*) AS RESULTADO
FROM auditoria_taxonomia
WHERE tabela='tipologias_master';

SELECT
    'VALIDACAO_HISTORICO' AS TESTE,
    COUNT(*) AS RESULTADO
FROM historico_tipologias
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_PRECEDENTE' AS TESTE,
    COUNT(*) AS RESULTADO
FROM precedentes_tecnicos
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT
    'VALIDACAO_PRECEDENTE_UNICO' AS TESTE,
    COUNT(*) AS RESULTADO
FROM precedentes_tecnicos
WHERE codigo_master='__SMOKE_TEST_001__';check_indexes.py

-- =====================================================
-- DASHBOARD
-- =====================================================

SELECT *
FROM vw_dashboard;

-- =====================================================
-- FOREIGN KEYS
-- =====================================================

PRAGMA foreign_key_check;

-- =====================================================
-- EXPORTACOES
-- =====================================================

SELECT *
FROM vw_export_tipologias
WHERE codigo_master='__SMOKE_TEST_001__';

SELECT *
FROM vw_export_equivalencias
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- RESULTADO FINAL
-- =====================================================

SELECT
    'SMOKE TEST CONCLUIDO' AS STATUS;

-- =====================================================
-- DASHBOARD
-- =====================================================

SELECT *
FROM vw_dashboard;

-- =====================================================
-- FOREIGN KEYS
-- =====================================================

PRAGMA foreign_key_check;

-- =====================================================
-- EXPORTACOES
-- ====================================================

-- =====================================================
-- DASHBOARD
-- =====================================================

SELECT *
FROM vw_dashboard;

-- =====================================================
-- FOREIGN KEYS
-- =====================================================

PRAGMA foreign_key_check;

-- =====================================================
-- EXPORTACOES
-- =====================================================

SELECT *
FROM vw_export_tipologias
LIMIT 10;

SELECT *
FROM vw_export_equivalencias
LIMIT 10;

-- =====================================================
-- FIM
-- =====================================================

SELECT
'SMOKE TEST CONCLUIDO'
AS STATUS;

-- EXECUTAR SOMENTE APOS VALIDAR RESULTADOS
-- =====================================================

-- =====================================================
-- APROVACAO
-- =====================================================

DELETE FROM aprovacao_latam
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

-- =====================================================
-- CHECKLIST
-- =====================================================

DELETE FROM checklist_classificacao
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

-- =====================================================
-- EVIDENCIAS
-- =====================================================

DELETE FROM evidencias
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

-- =====================================================
-- FILA HOMOLOGACAO
-- =====================================================

DELETE FROM fila_homologacao
WHERE classificacao_id IN
(
    SELECT id
    FROM registro_classificacao
    WHERE codigo_master='__SMOKE_TEST_001__'
);

-- =====================================================
-- PRECEDENTES GERADOS
-- =====================================================

DELETE FROM precedentes_tecnicos
WHERE codigo_precedente LIKE 'PREC-%';

-- =====================================================
-- AUDITORIA TESTE
-- =====================================================

DELETE FROM auditoria_taxonomia
WHERE observacao LIKE '%tipologia%';

-- =====================================================
-- HISTORICO TESTE
-- =====================================================

DELETE FROM historico_tipologias
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- CLASSIFICACOES
-- =====================================================

DELETE FROM registro_classificacao
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- EQUIVALENCIAS
-- =====================================================

DELETE FROM equivalencias_tipologias
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- TIPOLOGIAS PAIS
-- =====================================================

DELETE FROM tipologias_pais
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- TRADUCOES
-- =====================================================

DELETE FROM tipologias_traducao
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- TIPOLOGIA MASTER
-- =====================================================

DELETE FROM tipologias_master
WHERE codigo_master='__SMOKE_TEST_001__';

-- =====================================================
-- USUARIO TESTE
-- =====================================================

DELETE FROM usuarios
WHERE login='__SMOKE_ADMIN__';

COMMIT;