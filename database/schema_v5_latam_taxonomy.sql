-- =====================================================
-- DALMAS COST ENGINE
-- V5 LATAM TAXONOMY
-- PARTE 1/6
-- GOVERNANCA E SEGURANCA
-- =====================================================

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- =====================================================
-- USUARIOS
-- =====================================================

CREATE TABLE IF NOT EXISTS usuarios (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    login TEXT NOT NULL UNIQUE,

    nome TEXT NOT NULL,

    email TEXT,

    perfil TEXT NOT NULL,

    idioma TEXT DEFAULT 'PT',

    ativo INTEGER DEFAULT 1,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- IDIOMAS LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS idiomas_latam (

    codigo TEXT PRIMARY KEY,

    descricao TEXT NOT NULL
);

-- =====================================================
-- DOMINIOS
-- =====================================================

CREATE TABLE IF NOT EXISTS dominios (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    dominio TEXT NOT NULL,

    codigo TEXT NOT NULL,

    descricao TEXT NOT NULL,

    ordem_exibicao INTEGER DEFAULT 0,

    ativo INTEGER DEFAULT 1,

    UNIQUE(dominio,codigo),

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- CATEGORIAS MASTER
-- =====================================================

CREATE TABLE IF NOT EXISTS categorias_master (

    codigo TEXT PRIMARY KEY,

    descricao TEXT NOT NULL,

    ativo INTEGER DEFAULT 1,

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- ESCOPOS PATRIMONIAIS
-- =====================================================

CREATE TABLE IF NOT EXISTS escopos_patrimoniais (

    codigo TEXT PRIMARY KEY,

    descricao TEXT NOT NULL
);

-- =====================================================
-- STATUS WORKFLOW
-- =====================================================

CREATE TABLE IF NOT EXISTS status_workflow (

    codigo TEXT PRIMARY KEY,

    descricao TEXT NOT NULL
);

-- =====================================================
-- REGRAS LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS regras_latam (

    codigo TEXT PRIMARY KEY,

    titulo TEXT NOT NULL,

    descricao TEXT NOT NULL,

    versao TEXT NOT NULL,

    ativa INTEGER DEFAULT 1,

    CHECK (ativa IN (0,1))
);

-- =====================================================
-- AUDITORIA TAXONOMIA
-- =====================================================

CREATE TABLE IF NOT EXISTS auditoria_taxonomia (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    tabela TEXT NOT NULL,

    registro_id INTEGER,

    usuario_id INTEGER,

    acao TEXT NOT NULL,

    observacao TEXT,

    data_evento DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL
);

-- =====================================================
-- GOVERNANCA TIPOLOGIAS
-- =====================================================

CREATE TABLE IF NOT EXISTS governanca_tipologias (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo_master TEXT,

    responsavel_id INTEGER,

    comite_aprovacao TEXT,

    versao TEXT,

    status_codigo TEXT,

    observacao TEXT,

    data_evento DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(responsavel_id)
        REFERENCES usuarios(id)
);

-- =====================================================
-- SEEDS INICIAIS
-- =====================================================

INSERT OR IGNORE INTO idiomas_latam
VALUES ('PT','Português');

INSERT OR IGNORE INTO idiomas_latam
VALUES ('ES','Español');

INSERT OR IGNORE INTO idiomas_latam
VALUES ('EN','English');

-- =====================================================
-- CATEGORIAS
-- =====================================================

INSERT OR IGNORE INTO categorias_master
VALUES ('EDIFICACOES','Edificações',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('ENERGIA','Energia',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('HIDRAULICA','Hidráulica',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('INFRAESTRUTURA','Infraestrutura',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('MINERACAO','Mineração',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('INDUSTRIAL','Industrial',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('LOGISTICA','Logística',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('AMBIENTAL','Ambiental',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('SAUDE','Saúde',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('OBRAS_CIVIS','Obras Civis',1);

INSERT OR IGNORE INTO categorias_master
VALUES ('TECNOLOGIA','Tecnologia',1);

-- =====================================================
-- ESCOPOS PATRIMONIAIS
-- =====================================================

INSERT OR IGNORE INTO escopos_patrimoniais
VALUES ('EDIFICACAO','Edificação');

INSERT OR IGNORE INTO escopos_patrimoniais
VALUES ('BENFEITORIA','Benfeitoria');

INSERT OR IGNORE INTO escopos_patrimoniais
VALUES ('INFRAESTRUTURA','Infraestrutura');

INSERT OR IGNORE INTO escopos_patrimoniais
VALUES ('OBRA_CIVIL','Obra Civil');

INSERT OR IGNORE INTO escopos_patrimoniais
VALUES ('INSTALACAO_PERMANENTE','Instalação Permanente');

-- =====================================================
-- STATUS WORKFLOW
-- =====================================================

INSERT OR IGNORE INTO status_workflow
VALUES ('PENDENTE','Pendente');

INSERT OR IGNORE INTO status_workflow
VALUES ('EM_ANALISE','Em Análise');

INSERT OR IGNORE INTO status_workflow
VALUES ('APROVADO','Aprovado');

INSERT OR IGNORE INTO status_workflow
VALUES ('HOMOLOGADO','Homologado');

INSERT OR IGNORE INTO status_workflow
VALUES ('REJEITADO','Rejeitado');

-- =====================================================
-- REGRA MESTRA LATAM-001
-- =====================================================

INSERT OR IGNORE INTO regras_latam
(
    codigo,
    titulo,
    descricao,
    versao,
    ativa
)
VALUES
(
    'LATAM-001',
    'Classificação Patrimonial de Imóveis e Benfeitorias',
    'Classificar somente edificações, benfeitorias, infraestruturas, obras civis e instalações permanentes.',
    '1.0',
    1
);

COMMIT;

-- =====================================================
-- DALMAS COST ENGINE
-- V5 LATAM TAXONOMY
-- PARTE 2/6
-- TAXONOMIA LATAM
-- =====================================================

BEGIN TRANSACTION;

-- =====================================================
-- TIPOLOGIAS MASTER
-- =====================================================

CREATE TABLE IF NOT EXISTS tipologias_master (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo_master TEXT NOT NULL UNIQUE,

    tipologia_master TEXT NOT NULL,

    categoria_codigo TEXT NOT NULL,

    escopo_codigo TEXT NOT NULL,

    unidade_padrao TEXT,

    nivel_complexidade TEXT,

    ativo INTEGER DEFAULT 1,

    versao TEXT DEFAULT '1.0',

    criado_por INTEGER,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    atualizado_por INTEGER,

    atualizado_em DATETIME,

    FOREIGN KEY(criado_por)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(atualizado_por)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(categoria_codigo)
        REFERENCES categorias_master(codigo),

    FOREIGN KEY(escopo_codigo)
        REFERENCES escopos_patrimoniais(codigo),

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- TRADUCOES DAS TIPOLOGIAS
-- =====================================================

CREATE TABLE IF NOT EXISTS tipologias_traducao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo_master TEXT NOT NULL,

    idioma TEXT NOT NULL,

    descricao TEXT NOT NULL,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(codigo_master, idioma),

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE CASCADE,

    FOREIGN KEY(idioma)
        REFERENCES idiomas_latam(codigo)
);

-- =====================================================
-- TIPOLOGIAS POR PAIS
-- =====================================================

CREATE TABLE IF NOT EXISTS tipologias_pais (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais_codigo TEXT NOT NULL,

    codigo_master TEXT NOT NULL,

    descricao_local TEXT NOT NULL,

    idioma TEXT,

    ativo INTEGER DEFAULT 1,

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(pais_codigo)
        REFERENCES paises(codigo),

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE CASCADE,

    FOREIGN KEY(idioma)
        REFERENCES idiomas_latam(codigo),

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- HISTORICO DE TIPOLOGIAS
-- =====================================================

CREATE TABLE IF NOT EXISTS historico_tipologias (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo_master TEXT NOT NULL,

    campo_alterado TEXT NOT NULL,

    valor_anterior TEXT,

    valor_novo TEXT,

    usuario_id INTEGER,

    motivo_alteracao TEXT,

    data_alteracao DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE CASCADE,

    FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL
);

-- =====================================================
-- NOVAS TIPOLOGIAS
-- =====================================================

CREATE TABLE IF NOT EXISTS novas_tipologias (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais_codigo TEXT,

    descricao_original TEXT NOT NULL,

    categoria_sugerida TEXT,

    escopo_sugerido TEXT,

    analista_id INTEGER,

    status_codigo TEXT DEFAULT 'PENDENTE',

    justificativa TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(pais_codigo)
        REFERENCES paises(codigo),

    FOREIGN KEY(analista_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo)
);

-- =====================================================
-- TIPOLOGIAS CANDIDATAS
-- =====================================================

CREATE TABLE IF NOT EXISTS tipologias_candidatas (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    descricao_candidata TEXT NOT NULL,

    pais_codigo TEXT,

    frequencia INTEGER DEFAULT 1,

    codigo_sugerido TEXT,

    categoria_sugerida TEXT,

    escopo_sugerido TEXT,

    status_codigo TEXT DEFAULT 'EM_ANALISE',

    analista_id INTEGER,

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(pais_codigo)
        REFERENCES paises(codigo),

    FOREIGN KEY(analista_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo)
);

-- =====================================================
-- INDICES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_tipologias_master_codigo
ON tipologias_master(codigo_master);

CREATE INDEX IF NOT EXISTS idx_tipologias_master_categoria
ON tipologias_master(categoria_codigo);

CREATE INDEX IF NOT EXISTS idx_tipologias_master_escopo
ON tipologias_master(escopo_codigo);

CREATE INDEX IF NOT EXISTS idx_tipologias_pais_pais
ON tipologias_pais(pais_codigo);

CREATE INDEX IF NOT EXISTS idx_tipologias_pais_codigo
ON tipologias_pais(codigo_master);

CREATE INDEX IF NOT EXISTS idx_tipologias_traducao_codigo
ON tipologias_traducao(codigo_master);

CREATE INDEX IF NOT EXISTS idx_novas_tipologias_status
ON novas_tipologias(status_codigo);

CREATE INDEX IF NOT EXISTS idx_candidatas_status
ON tipologias_candidatas(status_codigo);

COMMIT;

-- =====================================================
-- DALMAS COST ENGINE
-- V5 LATAM TAXONOMY
-- PARTE 3/6
-- EQUIVALENCIAS E NORMALIZACAO
-- =====================================================

BEGIN TRANSACTION;

-- =====================================================
-- EQUIVALENCIAS DE TIPOLOGIAS
-- =====================================================

CREATE TABLE IF NOT EXISTS equivalencias_tipologias (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    pais_codigo TEXT NOT NULL,

    descricao_local TEXT NOT NULL,

    codigo_master TEXT NOT NULL,

    hash_registro TEXT UNIQUE,

    confianca REAL DEFAULT 1.0,

    status_codigo TEXT DEFAULT 'APROVADO',

    fonte TEXT,

    observacao TEXT,

    criado_por INTEGER,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    atualizado_em DATETIME,

    FOREIGN KEY(pais_codigo)
        REFERENCES paises(codigo),

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE CASCADE,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo),

    FOREIGN KEY(criado_por)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    CHECK (confianca >= 0),
    CHECK (confianca <= 1)
);

-- =====================================================
-- REGRAS DE NORMALIZACAO
-- =====================================================

CREATE TABLE IF NOT EXISTS regras_normalizacao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    tipo_regra TEXT NOT NULL,

    palavra_chave TEXT NOT NULL,

    padrao_aplicado TEXT,

    codigo_master TEXT,

    prioridade INTEGER DEFAULT 1,

    confianca REAL DEFAULT 1.0,

    status_codigo TEXT DEFAULT 'APROVADO',

    regra_latam TEXT,

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE SET NULL,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo),

    FOREIGN KEY(regra_latam)
        REFERENCES regras_latam(codigo),

    CHECK (confianca >= 0),
    CHECK (confianca <= 1)
);

-- =====================================================
-- STOPWORDS
-- =====================================================

CREATE TABLE IF NOT EXISTS stopwords (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    palavra TEXT NOT NULL,

    idioma TEXT NOT NULL,

    status_codigo TEXT DEFAULT 'APROVADO',

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(palavra, idioma),

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo),

    FOREIGN KEY(idioma)
        REFERENCES idiomas_latam(codigo)
);

-- =====================================================
-- DICIONARIO DE SINONIMOS
-- =====================================================

CREATE TABLE IF NOT EXISTS sinonimos_taxonomia (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    termo_original TEXT NOT NULL,

    termo_normalizado TEXT NOT NULL,

    idioma TEXT NOT NULL,

    confianca REAL DEFAULT 1.0,

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(idioma)
        REFERENCES idiomas_latam(codigo),

    CHECK (confianca >= 0),
    CHECK (confianca <= 1)
);

-- =====================================================
-- REGRAS DE INTERPRETACAO LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS interpretacoes_latam (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    expressao TEXT NOT NULL,

    interpretacao TEXT NOT NULL,

    codigo_master TEXT,

    regra_latam TEXT,

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE SET NULL,

    FOREIGN KEY(regra_latam)
        REFERENCES regras_latam(codigo)
);

-- =====================================================
-- MATRIZ DE DECISAO LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS matriz_decisao_latam (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    palavra_chave TEXT NOT NULL,

    tipo_objeto TEXT NOT NULL,

    resultado TEXT NOT NULL,

    codigo_master TEXT,

    regra_latam TEXT,

    observacao TEXT,

    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE SET NULL,

    FOREIGN KEY(regra_latam)
        REFERENCES regras_latam(codigo)
);

-- =====================================================
-- INDICES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_equiv_pais
ON equivalencias_tipologias(pais_codigo);

CREATE INDEX IF NOT EXISTS idx_equiv_descricao
ON equivalencias_tipologias(descricao_local);

CREATE INDEX IF NOT EXISTS idx_equiv_codigo
ON equivalencias_tipologias(codigo_master);

CREATE INDEX IF NOT EXISTS idx_equiv_hash
ON equivalencias_tipologias(hash_registro);

CREATE INDEX IF NOT EXISTS idx_norm_palavra
ON regras_normalizacao(palavra_chave);

CREATE INDEX IF NOT EXISTS idx_norm_codigo
ON regras_normalizacao(codigo_master);

CREATE INDEX IF NOT EXISTS idx_stopwords_palavra
ON stopwords(palavra);

CREATE INDEX IF NOT EXISTS idx_sinonimos_original
ON sinonimos_taxonomia(termo_original);

CREATE INDEX IF NOT EXISTS idx_sinonimos_normalizado
ON sinonimos_taxonomia(termo_normalizado);

-- =====================================================
-- SEEDS INICIAIS LATAM-001
-- =====================================================

INSERT OR IGNORE INTO stopwords
(
    palavra,
    idioma,
    status_codigo
)
VALUES
('PREDIO','PT','APROVADO');

INSERT OR IGNORE INTO stopwords
(
    palavra,
    idioma,
    status_codigo
)
VALUES
('EDIFICIO','ES','APROVADO');

INSERT OR IGNORE INTO stopwords
(
    palavra,
    idioma,
    status_codigo
)
VALUES
('AREA','PT','APROVADO');

INSERT OR IGNORE INTO stopwords
(
    palavra,
    idioma,
    status_codigo
)
VALUES
('ZONA','ES','APROVADO');

INSERT OR IGNORE INTO stopwords
(
    palavra,
    idioma,
    status_codigo
)
VALUES
('SETOR','PT','APROVADO');

INSERT OR IGNORE INTO stopwords
(
    palavra,
    idioma,
    status_codigo
)
VALUES
('SECTOR','ES','APROVADO');

-- =====================================================
-- SINONIMOS INICIAIS
-- =====================================================

INSERT OR IGNORE INTO sinonimos_taxonomia
(
    termo_original,
    termo_normalizado,
    idioma,
    confianca
)
VALUES
(
    'BODEGA',
    'ARMAZEM',
    'ES',
    1.0
);

INSERT OR IGNORE INTO sinonimos_taxonomia
(
    termo_original,
    termo_normalizado,
    idioma,
    confianca
)
VALUES
(
    'ALMACEN',
    'ARMAZEM',
    'ES',
    1.0
);

INSERT OR IGNORE INTO sinonimos_taxonomia
(
    termo_original,
    termo_normalizado,
    idioma,
    confianca
)
VALUES
(
    'GALPON',
    'GALPAO',
    'ES',
    1.0
);

INSERT OR IGNORE INTO sinonimos_taxonomia
(
    termo_original,
    termo_normalizado,
    idioma,
    confianca
)
VALUES
(
    'SUBESTACION',
    'SUBESTACAO',
    'ES',
    1.0
);

COMMIT;

-- =====================================================
-- DALMAS COST ENGINE
-- V5 LATAM TAXONOMY
-- PARTE 4/6
-- CLASSIFICACAO E WORKFLOW
-- =====================================================

BEGIN TRANSACTION;

-- =====================================================
-- REGISTRO DE CLASSIFICACAO
-- =====================================================

CREATE TABLE IF NOT EXISTS registro_classificacao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    data_analise DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    analista_id INTEGER,

    pais_codigo TEXT NOT NULL,

    descricao_original TEXT NOT NULL,

    evidencia_descricao TEXT,

    evidencia_contexto TEXT,

    categoria_sugerida TEXT,

    escopo_codigo TEXT,

    codigo_master TEXT,

    confianca REAL DEFAULT 0,

    status_codigo TEXT DEFAULT 'PENDENTE',

    regra_aplicada TEXT,

    observacao TEXT,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(analista_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(pais_codigo)
        REFERENCES paises(codigo),

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE SET NULL,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo),

    FOREIGN KEY(escopo_codigo)
        REFERENCES escopos_patrimoniais(codigo),

    FOREIGN KEY(regra_aplicada)
        REFERENCES regras_latam(codigo),

    CHECK (confianca >= 0),
    CHECK (confianca <= 1)
);

-- =====================================================
-- EVIDENCIAS
-- =====================================================

CREATE TABLE IF NOT EXISTS evidencias (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    classificacao_id INTEGER NOT NULL,

    tipo_evidencia TEXT NOT NULL,

    titulo TEXT,

    descricao TEXT,

    arquivo TEXT,

    caminho TEXT,

    hash_arquivo TEXT,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(classificacao_id)
        REFERENCES registro_classificacao(id)
        ON DELETE CASCADE
);

-- =====================================================
-- CHECKLIST LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS checklist_classificacao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    classificacao_id INTEGER NOT NULL,

    e_imovel INTEGER DEFAULT 0,

    e_benfeitoria INTEGER DEFAULT 0,

    e_infraestrutura INTEGER DEFAULT 0,

    e_equipamento INTEGER DEFAULT 0,

    e_instalacao_permanente INTEGER DEFAULT 0,

    conforme_latam001 INTEGER DEFAULT 0,

    observacao TEXT,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(classificacao_id)
        REFERENCES registro_classificacao(id)
        ON DELETE CASCADE,

    CHECK (e_imovel IN (0,1)),
    CHECK (e_benfeitoria IN (0,1)),
    CHECK (e_infraestrutura IN (0,1)),
    CHECK (e_equipamento IN (0,1)),
    CHECK (e_instalacao_permanente IN (0,1)),
    CHECK (conforme_latam001 IN (0,1))
);

-- =====================================================
-- APROVACAO LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS aprovacao_latam (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    classificacao_id INTEGER NOT NULL,

    revisor_id INTEGER,

    data_revisao DATETIME,

    resultado_revisao TEXT,

    parecer_revisao TEXT,

    divergencia_analista INTEGER DEFAULT 0,

    acao_corretiva TEXT,

    homologador_id INTEGER,

    data_homologacao DATETIME,

    status_final TEXT,

    precedente_tecnico TEXT,

    decisao_final TEXT,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(classificacao_id)
        REFERENCES registro_classificacao(id)
        ON DELETE CASCADE,

    FOREIGN KEY(revisor_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(homologador_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    CHECK (divergencia_analista IN (0,1))
);

-- =====================================================
-- FORMULARIO APROVACAO LATAM
-- =====================================================

CREATE TABLE IF NOT EXISTS formulario_aprovacao_latam (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    aprovacao_id INTEGER NOT NULL,

    evidencia_suficiente INTEGER DEFAULT 0,

    regra_confirmada TEXT,

    nivel_revisao TEXT,

    parecer_final TEXT,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(aprovacao_id)
        REFERENCES aprovacao_latam(id)
        ON DELETE CASCADE,

    CHECK (evidencia_suficiente IN (0,1))
);

-- =====================================================
-- PRECEDENTES TECNICOS
-- =====================================================

CREATE TABLE IF NOT EXISTS precedentes_tecnicos (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo_precedente TEXT UNIQUE,

    descricao_original TEXT NOT NULL,

    codigo_master TEXT,

    decisao_final TEXT NOT NULL,

    regra_aplicada TEXT,

    homologado_por INTEGER,

    data_homologacao DATETIME,

    observacao TEXT,

    FOREIGN KEY(codigo_master)
        REFERENCES tipologias_master(codigo_master)
        ON DELETE SET NULL,

    FOREIGN KEY(homologado_por)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(regra_aplicada)
        REFERENCES regras_latam(codigo)
);

-- =====================================================
-- FILA DE HOMOLOGACAO
-- =====================================================

CREATE TABLE IF NOT EXISTS fila_homologacao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    classificacao_id INTEGER NOT NULL,

    prioridade INTEGER DEFAULT 3,

    status_codigo TEXT DEFAULT 'PENDENTE',

    atribuida_para INTEGER,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(classificacao_id)
        REFERENCES registro_classificacao(id)
        ON DELETE CASCADE,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo),

    FOREIGN KEY(atribuida_para)
        REFERENCES usuarios(id)
        ON DELETE SET NULL
);

-- =====================================================
-- INDICES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_classificacao_pais
ON registro_classificacao(pais_codigo);

CREATE INDEX IF NOT EXISTS idx_classificacao_codigo
ON registro_classificacao(codigo_master);

CREATE INDEX IF NOT EXISTS idx_classificacao_status
ON registro_classificacao(status_codigo);

CREATE INDEX IF NOT EXISTS idx_classificacao_confianca
ON registro_classificacao(confianca);

CREATE INDEX IF NOT EXISTS idx_evidencias_classificacao
ON evidencias(classificacao_id);

CREATE INDEX IF NOT EXISTS idx_aprovacao_classificacao
ON aprovacao_latam(classificacao_id);

CREATE INDEX IF NOT EXISTS idx_precedente_codigo
ON precedentes_tecnicos(codigo_precedente);

CREATE INDEX IF NOT EXISTS idx_precedente_tipologia
ON precedentes_tecnicos(codigo_master);

CREATE INDEX IF NOT EXISTS idx_fila_status
ON fila_homologacao(status_codigo);

CREATE INDEX IF NOT EXISTS idx_fila_prioridade
ON fila_homologacao(prioridade);

COMMIT;

-- =====================================================
-- DALMAS COST ENGINE
-- V5 LATAM TAXONOMY
-- PARTE 5/6
-- EXPORTACAO E MULTILINGUE
-- =====================================================

BEGIN TRANSACTION;

-- =====================================================
-- CONFIGURACOES SISTEMA
-- =====================================================

CREATE TABLE IF NOT EXISTS configuracoes_sistema (

    chave TEXT PRIMARY KEY,

    valor TEXT,

    descricao TEXT,

    atualizado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- TRADUCOES INTERFACE
-- =====================================================

CREATE TABLE IF NOT EXISTS traducoes_sistema (

    chave TEXT NOT NULL,

    idioma TEXT NOT NULL,

    texto TEXT NOT NULL,

    atualizado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (chave, idioma),

    FOREIGN KEY(idioma)
        REFERENCES idiomas_latam(codigo)
);

-- =====================================================
-- EXPORTACOES
-- =====================================================

CREATE TABLE IF NOT EXISTS exportacoes (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    usuario_id INTEGER,

    modulo TEXT NOT NULL,

    formato TEXT NOT NULL,

    quantidade_registros INTEGER DEFAULT 0,

    caminho_arquivo TEXT,

    data_exportacao DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    observacao TEXT,

    FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL
);

-- =====================================================
-- TEMPLATES EXPORTACAO
-- =====================================================

CREATE TABLE IF NOT EXISTS export_templates (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    nome TEXT NOT NULL UNIQUE,

    formato TEXT NOT NULL,

    modulo TEXT NOT NULL,

    consulta_sql TEXT NOT NULL,

    ativo INTEGER DEFAULT 1,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- RELATORIOS
-- =====================================================

CREATE TABLE IF NOT EXISTS relatorios (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo TEXT NOT NULL UNIQUE,

    nome TEXT NOT NULL,

    descricao TEXT,

    consulta_sql TEXT,

    ativo INTEGER DEFAULT 1,

    criado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    CHECK (ativo IN (0,1))
);

-- =====================================================
-- DASHBOARD METRICAS
-- =====================================================

CREATE TABLE IF NOT EXISTS dashboard_metricas (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    indicador TEXT NOT NULL,

    valor REAL,

    data_referencia DATETIME,

    origem TEXT,

    atualizado_em DATETIME
        DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- LOG SISTEMA
-- =====================================================

CREATE TABLE IF NOT EXISTS log_sistema (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    nivel TEXT NOT NULL,

    modulo TEXT NOT NULL,

    mensagem TEXT NOT NULL,

    usuario_id INTEGER,

    data_evento DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL
);

-- =====================================================
-- PARAMETROS EXPORTACAO
-- =====================================================

CREATE TABLE IF NOT EXISTS parametros_exportacao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    formato TEXT NOT NULL,

    compressao INTEGER DEFAULT 0,

    incluir_cabecalho INTEGER DEFAULT 1,

    incluir_logotipo INTEGER DEFAULT 1,

    idioma_padrao TEXT DEFAULT 'PT',

    CHECK (compressao IN (0,1)),
    CHECK (incluir_cabecalho IN (0,1)),
    CHECK (incluir_logotipo IN (0,1))
);

-- =====================================================
-- FILA EXPORTACAO
-- =====================================================

CREATE TABLE IF NOT EXISTS fila_exportacao (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    usuario_id INTEGER,

    modulo TEXT,

    formato TEXT,

    status_codigo TEXT DEFAULT 'PENDENTE',

    data_solicitacao DATETIME
        DEFAULT CURRENT_TIMESTAMP,

    data_processamento DATETIME,

    arquivo_gerado TEXT,

    FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL,

    FOREIGN KEY(status_codigo)
        REFERENCES status_workflow(codigo)
);

-- =====================================================
-- INDICES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_exportacoes_data
ON exportacoes(data_exportacao);

CREATE INDEX IF NOT EXISTS idx_exportacoes_formato
ON exportacoes(formato);

CREATE INDEX IF NOT EXISTS idx_templates_nome
ON export_templates(nome);

CREATE INDEX IF NOT EXISTS idx_dashboard_indicador
ON dashboard_metricas(indicador);

CREATE INDEX IF NOT EXISTS idx_logs_modulo
ON log_sistema(modulo);

CREATE INDEX IF NOT EXISTS idx_fila_exportacao_status
ON fila_exportacao(status_codigo);

-- =====================================================
-- CONFIGURACOES INICIAIS
-- =====================================================

INSERT OR IGNORE INTO configuracoes_sistema
VALUES
(
    'IDIOMA_PADRAO',
    'PT',
    'Idioma padrao da aplicacao',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO configuracoes_sistema
VALUES
(
    'EXPORTAR_CSV',
    'TRUE',
    'Habilita exportacao CSV',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO configuracoes_sistema
VALUES
(
    'EXPORTAR_XLSX',
    'TRUE',
    'Habilita exportacao XLSX',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO configuracoes_sistema
VALUES
(
    'EXPORTAR_PDF',
    'TRUE',
    'Habilita exportacao PDF',
    CURRENT_TIMESTAMP
);

-- =====================================================
-- TEMPLATES
-- =====================================================

INSERT OR IGNORE INTO export_templates
(
    nome,
    formato,
    modulo,
    consulta_sql,
    ativo
)
VALUES
(
    'TIPOLOGIAS_MASTER_CSV',
    'CSV',
    'TIPOLOGIAS_MASTER',
    'SELECT * FROM tipologias_master',
    1
);

INSERT OR IGNORE INTO export_templates
(
    nome,
    formato,
    modulo,
    consulta_sql,
    ativo
)
VALUES
(
    'TIPOLOGIAS_MASTER_XLSX',
    'XLSX',
    'TIPOLOGIAS_MASTER',
    'SELECT * FROM tipologias_master',
    1
);

INSERT OR IGNORE INTO export_templates
(
    nome,
    formato,
    modulo,
    consulta_sql,
    ativo
)
VALUES
(
    'TIPOLOGIAS_MASTER_PDF',
    'PDF',
    'TIPOLOGIAS_MASTER',
    'SELECT * FROM tipologias_master',
    1
);

-- =====================================================
-- TRADUCOES BASICAS
-- =====================================================

INSERT OR IGNORE INTO traducoes_sistema
VALUES
(
    'BTN_SAVE',
    'PT',
    'Salvar',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO traducoes_sistema
VALUES
(
    'BTN_SAVE',
    'ES',
    'Guardar',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO traducoes_sistema
VALUES
(
    'BTN_SAVE',
    'EN',
    'Save',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO traducoes_sistema
VALUES
(
    'BTN_APPROVE',
    'PT',
    'Aprovar',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO traducoes_sistema
VALUES
(
    'BTN_APPROVE',
    'ES',
    'Aprobar',
    CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO traducoes_sistema
VALUES
(
    'BTN_APPROVE',
    'EN',
    'Approve',
    CURRENT_TIMESTAMP
);

COMMIT;

-- =====================================================
-- DALMAS COST ENGINE
-- V5 LATAM TAXONOMY
-- PARTE 6/6
-- TRIGGERS, VIEWS E VERSIONAMENTO
-- REVISAO FINAL
-- =====================================================

BEGIN TRANSACTION;

-- =====================================================
-- TRIGGER AUDITORIA TIPOLOGIAS
-- =====================================================

CREATE TRIGGER IF NOT EXISTS trg_tipologias_master_update

AFTER UPDATE
ON tipologias_master

WHEN
    OLD.tipologia_master <> NEW.tipologia_master
    OR OLD.categoria_codigo <> NEW.categoria_codigo
    OR OLD.escopo_codigo <> NEW.escopo_codigo

BEGIN

    INSERT INTO auditoria_taxonomia
    (
        tabela,
        registro_id,
        usuario_id,
        acao,
        observacao
    )
    VALUES
    (
        'tipologias_master',
        NEW.id,
        NEW.atualizado_por,
        'UPDATE',
        'ALTERACAO_ESTRUTURAL_TIPOLOGIA'
    );

END;

-- =====================================================
-- TRIGGER HISTORICO TIPOLOGIAS
-- =====================================================

CREATE TRIGGER IF NOT EXISTS trg_historico_tipologias

AFTER UPDATE
ON tipologias_master

WHEN
    OLD.tipologia_master <> NEW.tipologia_master

BEGIN

    INSERT INTO historico_tipologias
    (
        codigo_master,
        campo_alterado,
        valor_anterior,
        valor_novo,
        usuario_id
    )
    VALUES
    (
        NEW.codigo_master,
        'TIPOLOGIA_MASTER',
        OLD.tipologia_master,
        NEW.tipologia_master,
        NEW.atualizado_por
    );

END;

-- =====================================================
-- TRIGGER PRECEDENTE HOMOLOGADO
-- =====================================================

CREATE TRIGGER IF NOT EXISTS trg_precedente_homologado

AFTER UPDATE
ON aprovacao_latam

WHEN
    OLD.status_final <> 'HOMOLOGADO'
    AND
    NEW.status_final = 'HOMOLOGADO'

BEGIN

    INSERT OR IGNORE INTO precedentes_tecnicos
    (
        codigo_precedente,
        descricao_original,
        codigo_master,
        decisao_final,
        regra_aplicada,
        homologado_por,
        data_homologacao
    )

    SELECT

        'PREC-' || NEW.classificacao_id,

        rc.descricao_original,

        rc.codigo_master,

        NEW.decisao_final,

        rc.regra_aplicada,

        NEW.homologador_id,

        NEW.data_homologacao

    FROM registro_classificacao rc

    WHERE rc.id = NEW.classificacao_id;

END;
-- =====================================================
-- VIEW TIPOLOGIAS MASTER
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_tipologias_master AS

SELECT

    tm.codigo_master,
    tm.tipologia_master,

    cm.descricao AS categoria,

    ep.descricao AS escopo,

    tm.unidade_padrao,

    tm.nivel_complexidade,

    tm.ativo

FROM tipologias_master tm

LEFT JOIN categorias_master cm
ON tm.categoria_codigo = cm.codigo

LEFT JOIN escopos_patrimoniais ep
ON tm.escopo_codigo = ep.codigo;

-- =====================================================
-- VIEW EQUIVALENCIAS
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_equivalencias AS

SELECT

    et.id,
    et.pais_codigo,
    et.descricao_local,
    et.codigo_master,
    tm.tipologia_master,
    et.confianca,
    et.status_codigo

FROM equivalencias_tipologias et

INNER JOIN tipologias_master tm
ON tm.codigo_master = et.codigo_master;

-- =====================================================
-- VIEW CLASSIFICACOES
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_classificacoes AS

SELECT

    rc.id,
    rc.data_analise,
    rc.pais_codigo,
    rc.descricao_original,
    rc.codigo_master,
    tm.tipologia_master,
    rc.confianca,
    rc.status_codigo

FROM registro_classificacao rc

LEFT JOIN tipologias_master tm
ON tm.codigo_master = rc.codigo_master;

-- =====================================================
-- VIEW APROVACOES
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_aprovacoes AS

SELECT

    a.id,
    a.status_final,
    a.data_homologacao,
    rc.descricao_original,
    rc.codigo_master,
    tm.tipologia_master

FROM aprovacao_latam a

INNER JOIN registro_classificacao rc
ON rc.id = a.classificacao_id

LEFT JOIN tipologias_master tm
ON tm.codigo_master = rc.codigo_master;

-- =====================================================
-- VIEW DASHBOARD
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_dashboard AS

SELECT

    COALESCE(
        (SELECT COUNT(*) FROM tipologias_master WHERE ativo = 1),
        0
    ) AS total_tipologias_master,

    COALESCE(
        (SELECT COUNT(*) FROM equivalencias_tipologias),
        0
    ) AS total_equivalencias,

    COALESCE(
        (SELECT COUNT(*) FROM registro_classificacao),
        0
    ) AS total_classificacoes,

    COALESCE(
        (
            SELECT COUNT(*)
            FROM aprovacao_latam
            WHERE status_final = 'HOMOLOGADO'
        ),
        0
    ) AS total_homologadas,

    COALESCE(
        (SELECT COUNT(*) FROM precedentes_tecnicos),
        0
    ) AS total_precedentes;

-- =====================================================
-- VIEW EXPORT TIPOLOGIAS
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_export_tipologias AS

SELECT

    codigo_master,
    tipologia_master,
    categoria_codigo,
    escopo_codigo,
    unidade_padrao,
    nivel_complexidade

FROM tipologias_master

WHERE ativo = 1;

-- =====================================================
-- VIEW EXPORT EQUIVALENCIAS
-- =====================================================

CREATE VIEW IF NOT EXISTS vw_export_equivalencias AS

SELECT

    pais_codigo,
    descricao_local,
    codigo_master,
    confianca,
    status_codigo

FROM equivalencias_tipologias;

-- =====================================================
-- INDICES ADICIONAIS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_precedente_codigo
ON precedentes_tecnicos(codigo_precedente);

CREATE INDEX IF NOT EXISTS idx_precedente_tipologia
ON precedentes_tecnicos(codigo_master);

CREATE INDEX IF NOT EXISTS idx_precedente_descricao
ON precedentes_tecnicos(descricao_original);

CREATE INDEX IF NOT EXISTS idx_classificacao_descricao
ON registro_classificacao(descricao_original);

CREATE INDEX IF NOT EXISTS idx_equiv_descricao_local
ON equivalencias_tipologias(descricao_local);

-- =====================================================
-- TEMPLATES EXPORTACAO
-- =====================================================

INSERT OR IGNORE INTO export_templates
(
    nome,
    formato,
    modulo,
    consulta_sql,
    ativo
)
VALUES
(
    'EQUIVALENCIAS_CSV',
    'CSV',
    'EQUIVALENCIAS',
    'SELECT * FROM vw_export_equivalencias',
    1
);

INSERT OR IGNORE INTO export_templates
(
    nome,
    formato,
    modulo,
    consulta_sql,
    ativo
)
VALUES
(
    'EQUIVALENCIAS_XLSX',
    'XLSX',
    'EQUIVALENCIAS',
    'SELECT * FROM vw_export_equivalencias',
    1
);

INSERT OR IGNORE INTO export_templates
(
    nome,
    formato,
    modulo,
    consulta_sql,
    ativo
)
VALUES
(
    'EQUIVALENCIAS_PDF',
    'PDF',
    'EQUIVALENCIAS',
    'SELECT * FROM vw_export_equivalencias',
    1
);

-- =====================================================
-- VERSIONAMENTO SEGURO
-- =====================================================

INSERT INTO schema_version
(
    versao
)
SELECT
    'V5_LATAM_TAXONOMY'
WHERE NOT EXISTS
(
    SELECT 1
    FROM schema_version
    WHERE versao = 'V5_LATAM_TAXONOMY'
);

COMMIT;

-- =====================================================
-- VALIDACOES POS-INSTALACAO
-- =====================================================

-- PRAGMA foreign_key_check;
-- SELECT * FROM vw_dashboard;
-- SELECT * FROM schema_version;

-- =====================================================
-- FIM DA PARTE 6
-- =====================================================