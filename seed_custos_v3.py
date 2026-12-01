import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

dados = [

    (
        "ED-FRI",
        "CO",
        3200,
        "m²",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Câmaras frias"
    ),

    (
        "EST-COB",
        "CO",
        850,
        "m²",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Coberturas metálicas"
    ),

    (
        "FC-MUR",
        "CO",
        450,
        "m²",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Muros e cercamentos"
    ),

    (
        "IE-BOM",
        "CO",
        950,
        "unid",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Bombas industriais"
    ),

    (
        "IE-CAL",
        "CO",
        1800,
        "m²",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Caldeiras"
    ),

    (
        "IE-CCM",
        "CO",
        2100,
        "m²",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Centro de controle de motores"
    ),

    (
        "IE-COM",
        "CO",
        1600,
        "m²",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Compressores"
    ),

    (
        "IH-PRK",
        "CO",
        780,
        "m",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Pipe racks"
    ),

    (
        "OC-DIQ",
        "CO",
        600,
        "m³",
        "COP",
        "BASE TESTE",
        "2026-01-01",
        "Diques e contenções"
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
    f"{cursor.rowcount} custos adicionados."
)

conn.close()