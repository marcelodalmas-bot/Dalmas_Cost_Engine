import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

dados = [

    (
        "IE-ILU",
        "CO",
        450,
        "unid",
        "COP",
        "IGAC",
        "2026-01-01",
        "Postes e infraestrutura de iluminação"
    )
]

cursor.executemany(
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
    dados
)

conn.commit()

print(
    f"{cursor.rowcount} custo cadastrado."
)

conn.close()