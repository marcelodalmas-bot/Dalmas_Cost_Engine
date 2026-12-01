import pandas as pd
import sqlite3
import unicodedata

ARQUIVO = "CALCULOS_PLANILHA_MODELO.xlsx"


def normalizar(texto):

    texto = str(texto)

    texto = unicodedata.normalize(
        "NFKD",
        texto
    )

    texto = texto.encode(
        "ASCII",
        "ignore"
    ).decode("ASCII")

    return texto.upper()


def carregar_regras():

    conn = sqlite3.connect("dalmas.db")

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

    if pd.isna(texto):
        return "SEM_DESCRICAO", "NENHUMA"

    texto_normalizado = normalizar(texto)

    regras = carregar_regras()

    for palavra, tipologia in regras:

        if normalizar(palavra) in texto_normalizado:

            return tipologia, palavra

    return "REVISAO_MANUAL", "NENHUMA"


print("Lendo planilha...")

df = pd.read_excel(
    ARQUIVO,
    sheet_name="DADOS",
    header=3
)

print(f"Registros encontrados: {len(df)}")

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute(
    "DELETE FROM classificacoes"
)

tipologias = []

for _, row in df.iterrows():

    patrimonio = str(row["Patrimonio"])

    descricao = row["Descripción"]

    tipologia, palavra = classificar(descricao)

    tipologias.append(tipologia)

    confianca = 100

    if tipologia == "REVISAO_MANUAL":
        confianca = 0

    cursor.execute(
        """
        INSERT INTO classificacoes
        (
            patrimonio,
            descricao_original,
            palavra_encontrada,
            tipologia_encontrada,
            confianca
        )
        VALUES
        (?, ?, ?, ?, ?)
        """,
        (
            patrimonio,
            str(descricao),
            palavra,
            tipologia,
            confianca
        )
    )

df["TIPOLOGIA_CLASSIFICADA"] = tipologias

conn.commit()
conn.close()

arquivo_saida = "resultado_classificacao.xlsx"

df.to_excel(
    arquivo_saida,
    index=False
)

print(
    f"Arquivo gerado: {arquivo_saida}"
)

print(
    "Classificações gravadas no banco."
)