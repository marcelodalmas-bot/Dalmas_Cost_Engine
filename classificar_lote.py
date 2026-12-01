import sqlite3

DB = "dalmas.db"


def carregar_regras():

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        palavra_chave,
        codigo_tipologia
    FROM palavras_chave
    WHERE ativo = 1
    ORDER BY LENGTH(palavra_chave) DESC
    """)

    regras = cursor.fetchall()

    conn.close()

    return regras


def classificar(texto):

    texto = texto.upper()

    regras = carregar_regras()

    for palavra, tipologia in regras:

        if palavra.upper() in texto:

            return tipologia

    return "REVISAO_MANUAL"


ativos = [

    "SUBESTACION ELECTRICA",

    "PIPE RACK INDUSTRIAL",

    "PLANTA DE TRATAMIENTO DE AGUAS RESIDUALES",

    "FABRICA DE MARGARINAS",

    "CAMARA FRIA / CAVA"
]

for ativo in ativos:

    print(
        ativo,
        "=>",
        classificar(ativo)
    )