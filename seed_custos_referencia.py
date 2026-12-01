import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

dados = [

    (
        "IE-SUB",
        "CO",
        1200,
        "m²",
        "COP",
        "IGAC",
        "2026-01-01",
        "Subestações elétricas"
    ),

    (
        "IA-PTAR",
        "CO",
        3500,
        "m²",
        "COP",
        "IGAC",
        "2026-01-01",
        "Plantas de tratamento"
    ),

    (
        "ED-IND",
        "CO",
        2800,
        "m²",
        "COP",
        "IGAC",
        "2026-01-01",
        "Edificações industriais"
    ),

    (
        "ED-LOG",
        "CO",
        2200,
        "m²",
        "COP",
        "IGAC",
        "2026-01-01",
        "Centros logísticos"
    ),

    (
        "ED-ADM",
        "CO",
        2500,
        "m²",
        "COP",
        "IGAC",
        "2026-01-01",
        "Edificações administrativas"
    ),

    (
        "PV-CON",
        "CO",
        180,
        "m²",
        "COP",
        "IGAC",
        "2026-01-01",
        "Pavimentação em concreto"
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
    f"{cursor.rowcount} custos cadastrados."
)

conn.close()