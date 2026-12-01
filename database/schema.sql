CREATE TABLE IF NOT EXISTS paises
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo TEXT UNIQUE,
    nome TEXT,
    idioma TEXT,
    moeda TEXT
);

CREATE TABLE IF NOT EXISTS tipologias
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo TEXT UNIQUE,
    descricao TEXT
);

CREATE TABLE IF NOT EXISTS auditoria
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT,

    descricao TEXT,

    classificacao TEXT,

    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tipologias_master
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo TEXT UNIQUE,

    nome_pt TEXT,

    nome_es TEXT,

    nome_en TEXT,

    classe TEXT,

    ativo INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS tipologias_pais
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais_codigo TEXT,

    codigo_tipologia TEXT,

    descricao_local TEXT
);

CREATE TABLE IF NOT EXISTS palavras_chave
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    palavra_chave TEXT NOT NULL,

    codigo_tipologia TEXT NOT NULL,

    peso INTEGER DEFAULT 100,

    idioma TEXT DEFAULT 'ES',

    ativo INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS classificacoes
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT,

    descricao_original TEXT,

    palavra_encontrada TEXT,

    tipologia_encontrada TEXT,

    confianca INTEGER,

    data_classificacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS fotos
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT NOT NULL,

    tipo_foto TEXT,

    caminho_arquivo TEXT NOT NULL,

    hash_arquivo TEXT UNIQUE,

    tamanho_bytes INTEGER,

    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS revisoes_humanas
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT NOT NULL,

    descricao_original TEXT,

    tipologia_sistema TEXT,

    tipologia_humana TEXT NOT NULL,

    justificativa TEXT,

    avaliador TEXT,

    data_revisao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS custos_referencia
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo_tipologia TEXT NOT NULL,

    pais TEXT NOT NULL,

    valor_unitario REAL NOT NULL,

    unidade TEXT NOT NULL,

    moeda TEXT NOT NULL,

    fonte TEXT,

    data_referencia DATE,

    observacoes TEXT
);

CREATE TABLE IF NOT EXISTS patrimonios
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT UNIQUE,

    descricao TEXT,

    area REAL,

    unidade TEXT,

    tipologia TEXT,

    importado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS avaliacoes
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT,

    tipologia TEXT,

    quantidade REAL,

    unidade TEXT,

    valor_unitario REAL,

    vrn REAL,

    data_calculo TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS inteligencia_custos
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patrimonio TEXT NOT NULL,

    tipologia TEXT,

    custo_min REAL,

    custo_max REAL,

    custo_sugerido REAL,

    confianca REAL,

    fonte_principal TEXT,

    classe_tecnica TEXT,

    justificativa TEXT,

    score_texto REAL,

    score_imagem REAL,

    score_norma REAL,

    data_analise TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS custos_normativos
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    tipologia TEXT NOT NULL,

    pais TEXT NOT NULL,

    classe_tecnica TEXT,

    fonte TEXT,

    categoria_normativa TEXT,

    faixa_min REAL,

    faixa_max REAL,

    unidade TEXT,

    moeda TEXT,

    data_referencia DATE,

    observacoes TEXT
);