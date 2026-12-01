PRAGMA foreign_keys = ON;

-- =====================================================
-- PAISES
-- =====================================================

CREATE TABLE IF NOT EXISTS paises (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    moeda_padrao TEXT NOT NULL,
    idioma TEXT,
    ativo INTEGER DEFAULT 1
);

-- =====================================================
-- MOEDAS
-- =====================================================

CREATE TABLE IF NOT EXISTS moedas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    simbolo TEXT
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
    descricao TEXT,
    tipologia TEXT,
    classe_tecnica TEXT,
    pais TEXT NOT NULL,
    regiao TEXT,
    cidade TEXT,
    moeda_local TEXT,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- FOTOS
-- =====================================================

CREATE TABLE IF NOT EXISTS fotos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patrimonio TEXT NOT NULL,
    caminho_arquivo TEXT NOT NULL,
    data_indexacao DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_fotos_patrimonio
ON fotos (patrimonio);

-- =====================================================
-- CUSTOS NORMATIVOS
-- =====================================================

CREATE TABLE IF NOT EXISTS custos_normativos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pais TEXT NOT NULL,
    tipologia TEXT NOT NULL,
    classe_tecnica TEXT,
    fonte TEXT NOT NULL,
    custo_min REAL,
    custo_max REAL,
    moeda TEXT NOT NULL,
    vigencia DATE
);

CREATE INDEX IF NOT EXISTS idx_normativos_pais
ON custos_normativos (pais);

CREATE INDEX IF NOT EXISTS idx_normativos_tipologia
ON custos_normativos (tipologia);

-- =====================================================
-- PREÇOS DE MERCADO
-- =====================================================

CREATE TABLE IF NOT EXISTS precos_mercado (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pais TEXT NOT NULL,
    tipologia TEXT,
    fornecedor TEXT,
    produto TEXT,
    preco REAL,
    moeda TEXT,
    url TEXT,
    data_cotacao DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_mercado_pais
ON precos_mercado (pais);

CREATE INDEX IF NOT EXISTS idx_mercado_tipologia
ON precos_mercado (tipologia);

-- =====================================================
-- HISTORICO DE PREÇOS
-- =====================================================

CREATE TABLE IF NOT EXISTS historico_precos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pais TEXT,
    tipologia TEXT,
    preco REAL,
    moeda TEXT,
    data_referencia DATE
);

-- =====================================================
-- INTELIGENCIA DE CUSTOS V4
-- =====================================================

CREATE TABLE IF NOT EXISTS inteligencia_custos_v4 (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT NOT NULL,

    pais TEXT NOT NULL,

    moeda TEXT,

    tipologia TEXT,

    classe_tecnica TEXT,

    custo_min REAL,

    custo_max REAL,

    custo_sugerido REAL,

    preco_mercado REAL,

    diferenca_mercado REAL,

    fonte_principal TEXT,

    score_texto REAL,

    score_norma REAL,

    score_visual REAL,

    score_mercado REAL,

    confianca REAL,

    foto_encontrada INTEGER DEFAULT 0,

    classe_visual TEXT,

    caminho_foto TEXT,

    modelo_visual TEXT,

    validacao_visual TEXT,

    data_processamento DATETIME
        DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_inteligencia_v4_patrimonio
ON inteligencia_custos_v4 (patrimonio);

CREATE INDEX IF NOT EXISTS idx_inteligencia_v4_pais
ON inteligencia_custos_v4 (pais);

CREATE INDEX IF NOT EXISTS idx_inteligencia_v4_confianca
ON inteligencia_custos_v4 (confianca);

-- =====================================================
-- AUDITORIA
-- =====================================================

CREATE TABLE IF NOT EXISTS auditoria_processamento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT,

    etapa TEXT,

    status TEXT,

    observacao TEXT,

    data_execucao DATETIME
        DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- DADOS INICIAIS
-- =====================================================

INSERT OR IGNORE INTO moedas
(codigo,nome,simbolo)
VALUES
('BRL','Real Brasileiro','R$'),
('COP','Peso Colombiano','$'),
('PEN','Sol Peruano','S/'),
('CLP','Peso Chileno','$'),
('MXN','Peso Mexicano','$'),
('ARS','Peso Argentino','$'),
('USD','Dólar Americano','$');

INSERT OR IGNORE INTO paises
(codigo,nome,moeda_padrao,idioma)
VALUES
('BR','Brasil','BRL','pt-BR'),
('CO','Colômbia','COP','es-CO'),
('PE','Peru','PEN','es-PE'),
('CL','Chile','CLP','es-CL'),
('MX','México','MXN','es-MX'),
('AR','Argentina','ARS','es-AR');