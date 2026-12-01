import sqlite3


def carregar_regras():

    conn = sqlite3.connect("../dalmas.db")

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


def classify(text):

    text = text.upper()

    regras = carregar_regras()

    for palavra, tipologia in regras:

        if palavra.upper() in text:

            return tipologia

    return "REVISAO_MANUAL"


print(classify("SUBESTACION ELECTRICA"))

print(classify("PIPE RACK INDUSTRIAL"))

print(classify("PLANTA DE TRATAMIENTO DE AGUAS RESIDUALES"))

print(classify("FABRICA DE MARGARINAS"))

print(classify("CAMARA FRIA / CAVA"))