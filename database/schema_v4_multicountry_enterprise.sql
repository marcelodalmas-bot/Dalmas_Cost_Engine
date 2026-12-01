PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- =====================================================
-- DALMAS COST ENGINE
-- V4 MULTICOUNTRY ENTERPRISE LATAM
-- =====================================================

-- =====================================================
-- SCHEMA VERSION
-- =====================================================

CREATE TABLE IF NOT EXISTS schema_version (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    versao TEXT NOT NULL,

    data_aplicacao DATETIME
        DEFAULT CURRENT_TIMESTAMP
);
-- =====================================================
-- MOEDAS
-- =====================================================

CREATE TABLE IF NOT EXISTS moedas (

    codigo TEXT PRIMARY KEY,

    nome TEXT NOT NULL,

    simbolo TEXT
);

-- =====================================================
-- PAISES
-- =====================================================

CREATE TABLE IF NOT EXISTS paises (

    codigo TEXT PRIMARY KEY,

    nome TEXT NOT NULL,

    moeda_padrao TEXT NOT NULL,

    idioma TEXT,

    ativo INTEGER DEFAULT 1,

    FOREIGN KEY (
        moeda_padrao
    )
    REFERENCES moedas(codigo),

    CHECK (
        ativo IN (0,1)
    )
);

-- =====================================================
-- CAMBIO
-- =====================================================

CREATE TABLE IF NOT EXISTS cambio (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    moeda_origem TEXT NOT NULL,

    moeda_destino TEXT NOT NULL,

    cotacao REAL NOT NULL,

    data_referencia DATE NOT NULL,

    FOREIGN KEY (
        moeda_origem
    )
    REFERENCES moedas(codigo),

    FOREIGN KEY (
        moeda_destino
    )
    REFERENCES moedas(codigo),

    CHECK (
        cotacao > 0
    ),

    UNIQUE (
        moeda_origem,
        moeda_destino,
        data_referencia
    )
);

-- =====================================================
-- PATRIMONIOS
-- =====================================================

CREATE TABLE IF NOT EXISTS patrimonios (

    patrimonio TEXT PRIMARY KEY,

    descricao TEXT NOT NULL,

    tipologia TEXT,

    classe_tecnica TEXT,

    pais TEXT NOT NULL,

    regiao TEXT,

    cidade TEXT,

    moeda_local TEXT NOT NULL,

    data_cadastro DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (
        pais
    )
    REFERENCES paises(codigo),

    FOREIGN KEY (
        moeda_local
    )
    REFERENCES moedas(codigo)
);

-- =====================================================
-- FOTOS
-- =====================================================

CREATE TABLE IF NOT EXISTS fotos (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT NOT NULL,

    caminho_arquivo TEXT NOT NULL,

    data_indexacao DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (
        patrimonio
    )
    REFERENCES patrimonios(
        patrimonio
    )
    ON DELETE CASCADE
);

-- =====================================================
-- CUSTOS NORMATIVOS
-- =====================================================

CREATE TABLE IF NOT EXISTS custos_normativos (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais TEXT NOT NULL,

    tipologia TEXT NOT NULL,

    classe_tecnica TEXT,

    fonte TEXT NOT NULL,

    custo_min REAL NOT NULL,

    custo_max REAL NOT NULL,

    moeda TEXT NOT NULL,

    vigencia DATE,

    FOREIGN KEY (pais)
        REFERENCES paises(codigo),

    FOREIGN KEY (moeda)
        REFERENCES moedas(codigo),

    CHECK (
        custo_min >= 0
    ),

    CHECK (
        custo_max >= custo_min
    )
);

-- =====================================================
-- PREÇOS DE MERCADO
-- =====================================================

CREATE TABLE IF NOT EXISTS precos_mercado (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais TEXT NOT NULL,

    tipologia TEXT,

    fornecedor TEXT NOT NULL,

    produto TEXT NOT NULL,

    preco REAL NOT NULL,

    moeda TEXT NOT NULL,

    url TEXT,

    data_cotacao DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (pais)
        REFERENCES paises(codigo),

    FOREIGN KEY (moeda)
        REFERENCES moedas(codigo),

    CHECK (
        preco > 0
    )
);

-- =====================================================
-- HISTORICO PREÇOS
-- =====================================================

CREATE TABLE IF NOT EXISTS historico_precos (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais TEXT NOT NULL,

    tipologia TEXT NOT NULL,

    preco REAL NOT NULL,

    moeda TEXT NOT NULL,

    data_referencia DATE NOT NULL,

    FOREIGN KEY (pais)
        REFERENCES paises(codigo),

    FOREIGN KEY (moeda)
        REFERENCES moedas(codigo),

    CHECK (
        preco > 0
    )
);

CREATE TABLE IF NOT EXISTS inteligencia_custos_v4 (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT NOT NULL,

    pais TEXT NOT NULL,

    moeda TEXT NOT NULL,

    tipologia TEXT,

    classe_tecnica TEXT,

    custo_min REAL,

    custo_max REAL,

    custo_sugerido REAL,

    preco_mercado REAL,

    diferenca_mercado REAL,

    fonte_principal TEXT,

    score_texto REAL DEFAULT 0,

    score_norma REAL DEFAULT 0,

    score_visual REAL DEFAULT 0,

    score_mercado REAL DEFAULT 0,

    confianca REAL DEFAULT 0,

    foto_encontrada INTEGER DEFAULT 0,

    classe_visual TEXT,

    caminho_foto TEXT,

    modelo_visual TEXT,

    validacao_visual TEXT,

    data_processamento DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (patrimonio)
        REFERENCES patrimonios(patrimonio)
        ON DELETE CASCADE,

    FOREIGN KEY (pais)
        REFERENCES paises(codigo),

    FOREIGN KEY (moeda)
        REFERENCES moedas(codigo),

    CHECK (foto_encontrada IN (0,1)),

    CHECK (score_texto BETWEEN 0 AND 100),

    CHECK (score_norma BETWEEN 0 AND 100),

    CHECK (score_visual BETWEEN 0 AND 100),

    CHECK (score_mercado BETWEEN 0 AND 100),

    CHECK (confianca BETWEEN 0 AND 100)
);

CREATE TABLE IF NOT EXISTS auditoria_processamento (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT,

    etapa TEXT NOT NULL,

    status TEXT NOT NULL,

    observacao TEXT,

    data_execucao DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (patrimonio)
        REFERENCES patrimonios(
            patrimonio
        )
);

CREATE TABLE IF NOT EXISTS parametros_sistema (

    chave TEXT PRIMARY KEY,

    valor TEXT,

    descricao TEXT
);

CREATE INDEX IF NOT EXISTS idx_patrimonios_pais
ON patrimonios(pais);

CREATE INDEX IF NOT EXISTS idx_fotos_patrimonio
ON fotos(patrimonio);

CREATE INDEX IF NOT EXISTS idx_normativos_pais
ON custos_normativos(pais);

CREATE INDEX IF NOT EXISTS idx_normativos_tipologia
ON custos_normativos(tipologia);

CREATE INDEX IF NOT EXISTS idx_mercado_pais
ON precos_mercado(pais);

CREATE INDEX IF NOT EXISTS idx_mercado_tipologia
ON precos_mercado(tipologia);

CREATE INDEX IF NOT EXISTS idx_inteligencia_patrimonio
ON inteligencia_custos_v4(patrimonio);

CREATE INDEX IF NOT EXISTS idx_inteligencia_pais
ON inteligencia_custos_v4(pais);

CREATE INDEX IF NOT EXISTS idx_inteligencia_confianca
ON inteligencia_custos_v4(confianca);

INSERT OR IGNORE INTO moedas VALUES
('BRL','Real Brasileiro','R$');

INSERT OR IGNORE INTO moedas VALUES
('USD','Dólar Americano','$');

INSERT OR IGNORE INTO moedas VALUES
('COP','Peso Colombiano','$');

INSERT OR IGNORE INTO moedas VALUES
('PEN','Sol Peruano','S/');

INSERT OR IGNORE INTO moedas VALUES
('CLP','Peso Chileno','$');

INSERT OR IGNORE INTO moedas VALUES
('MXN','Peso Mexicano','$');

INSERT OR IGNORE INTO moedas VALUES
('ARS','Peso Argentino','$');

INSERT OR IGNORE INTO moedas VALUES
('UYU','Peso Uruguaio','$');

INSERT OR IGNORE INTO moedas VALUES
('PYG','Guarani','Gs');

INSERT OR IGNORE INTO moedas VALUES
('BOB','Boliviano','Bs');

INSERT OR IGNORE INTO paises
VALUES ('BR','Brasil','BRL','pt-BR',1);

INSERT OR IGNORE INTO paises
VALUES ('CO','Colômbia','COP','es-CO',1);

INSERT OR IGNORE INTO paises
VALUES ('PE','Peru','PEN','es-PE',1);

INSERT OR IGNORE INTO paises
VALUES ('CL','Chile','CLP','es-CL',1);

INSERT OR IGNORE INTO paises
VALUES ('MX','México','MXN','es-MX',1);

INSERT OR IGNORE INTO paises
VALUES ('AR','Argentina','ARS','es-AR',1);

INSERT OR IGNORE INTO paises
VALUES ('EC','Equador','USD','es-EC',1);

INSERT OR IGNORE INTO paises
VALUES ('UY','Uruguai','UYU','es-UY',1);

INSERT OR IGNORE INTO paises
VALUES ('PY','Paraguai','PYG','es-PY',1);

INSERT OR IGNORE INTO paises
VALUES ('BO','Bolívia','BOB','es-BO',1);

INSERT INTO schema_version (
    versao
)
VALUES (
    'V4_MULTICOUNTRY_ENTERPRISE_LATAM'
);

COMMIT;