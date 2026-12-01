import sqlite3
import pandas as pd

ARQUIVO = "BASE_CUSTOS_LATAM.xlsx"

print("Lendo planilha...")

df = pd.read_excel(
    ARQUIVO,
    sheet_name="Custos"
)

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute(
    "DELETE FROM custos_referencia"
)

for _, row in df.iterrows():

    cursor.execute(
        """
        INSERT INTO custos_referencia
        (
            codigo_tipologia,
            pais,
            valor_unitario,
            unidade,
            moeda,
            fonte,
            data_referencia,
            observacoes
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            row["codigo_tipologia"],
            row["pais"],
            row["valor_unitario"],
            row["unidade"],
            row["moeda"],
            row.get("fonte"),
            row.get("data_referencia"),
            row.get("observacoes")
        )
    )

conn.commit()

print(
    f"{len(df)} custos importados."
)

conn.close()