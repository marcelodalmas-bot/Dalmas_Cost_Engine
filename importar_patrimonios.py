import sqlite3
import pandas as pd

ARQUIVO = "CALCULOS_PLANILHA_MODELO.xlsx"

print()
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
    "DELETE FROM patrimonios"
)

importados = 0

for _, row in df.iterrows():

    patrimonio = str(
        row["Patrimonio"]
    ).strip()

    descricao = str(
        row["Descripción"]
    ).strip()

    area = row["Superficie"]

    unidade = row["Unidad"]

    cursor.execute(
        """
        SELECT
            tipologia_encontrada
        FROM classificacoes
        WHERE patrimonio = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (patrimonio,)
    )

    resultado = cursor.fetchone()

    tipologia = None

    if resultado:
        tipologia = resultado[0]

    cursor.execute(
        """
        INSERT INTO patrimonios
        (
            patrimonio,
            descricao,
            area,
            unidade,
            tipologia
        )
        VALUES
        (?, ?, ?, ?, ?)
        """,
        (
            patrimonio,
            descricao,
            area,
            unidade,
            tipologia
        )
    )

    importados += 1

conn.commit()

conn.close()

print()
print(
    f"{importados} patrimônios importados."
)