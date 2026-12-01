BEGIN TRANSACTION;

-- =====================================================
-- SINAPI
-- =====================================================

CREATE TABLE IF NOT EXISTS sinapi_2296_new (

    periodo_codigo TEXT NOT NULL,
    periodo TEXT,

    variavel_codigo TEXT NOT NULL,
    variavel_nome TEXT,

    valor REAL,
    unidade TEXT,

    data_coleta DATETIME,

    UNIQUE (
        periodo_codigo,
        variavel_codigo
    )
);

INSERT OR IGNORE INTO sinapi_2296_new
SELECT *
FROM sinapi_2296;

DROP TABLE IF EXISTS sinapi_2296;

ALTER TABLE sinapi_2296_new
RENAME TO sinapi_2296;

CREATE UNIQUE INDEX IF NOT EXISTS idx_sinapi_2296
ON sinapi_2296 (
    periodo_codigo,
    variavel_codigo
);

-- =====================================================
-- ICOCED
-- =====================================================

CREATE TABLE IF NOT EXISTS co_icoced_new (

    ano INTEGER NOT NULL,
    mes TEXT NOT NULL,

    indice REAL,
    variacao_mensal REAL,
    variacao_ano REAL,
    variacao_anual REAL,

    data_coleta DATETIME,

    UNIQUE (
        ano,
        mes
    )
);

INSERT OR IGNORE INTO co_icoced_new
SELECT *
FROM co_icoced;

DROP TABLE IF EXISTS co_icoced;

ALTER TABLE co_icoced_new
RENAME TO co_icoced;

CREATE UNIQUE INDEX IF NOT EXISTS idx_co_icoced
ON co_icoced (
    ano,
    mes
);

-- =====================================================
-- CONTROLE DAS FONTES
-- =====================================================

CREATE TABLE IF NOT EXISTS fontes_atualizacao (

    fonte_codigo TEXT PRIMARY KEY,

    pais_codigo TEXT,
    tabela_destino TEXT,

    ultima_coleta DATETIME,

    total_registros INTEGER,

    status TEXT
);

INSERT OR REPLACE INTO fontes_atualizacao (
    fonte_codigo,
    pais_codigo,
    tabela_destino,
    status
)
VALUES
(
    'BR_SINAPI_CUSTO_M2',
    'BR',
    'sinapi_2296',
    'ATIVO'
),
(
    'CO_DANE_ICOCED',
    'CO',
    'co_icoced',
    'ATIVO'
);

COMMIT;