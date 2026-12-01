import sqlite3

conn = sqlite3.connect("dalmas.db")
cursor = conn.cursor()

dados = [

    (
        "ED-ADM",
        "CO",
        "Edificacoes Administrativas",
        "DANE-ICOCED",
        "Oficinas",
        2500,
        3500,
        "m²",
        "COP",
        "2026-01-01",
        "Escritorios administrativos"
    ),

    (
        "ED-IND",
        "CO",
        "Edificacoes Industriais",
        "DANE-ICOCIV",
        "Plantas Industriais",
        2200,
        4200,
        "m²",
        "COP",
        "2026-01-01",
        "Instalacoes industriais"
    ),

    (
        "ED-LOG",
        "CO",
        "Centros Logisticos",
        "DANE-ICOCED",
        "Bodegas",
        1800,
        2800,
        "m²",
        "COP",
        "2026-01-01",
        "Armazens e centros logisticos"
    ),

    (
        "IE-SUB",
        "CO",
        "Subestacao Industrial",
        "DANE-ICOCIV",
        "Infraestrutura Eletrica",
        1200,
        1450,
        "m²",
        "COP",
        "2026-01-01",
        "Subestacoes eletricas"
    ),

    (
        "IE-ILU",
        "CO",
        "Iluminacao Externa",
        "INVIAS",
        "Infraestrutura Urbana",
        420,
        510,
        "unid",
        "COP",
        "2026-01-01",
        "Postes de iluminacao"
    ),

    (
        "PV-CON",
        "CO",
        "Pavimentacao Concreto",
        "INVIAS",
        "Pavimentos",
        150,
        250,
        "m²",
        "COP",
        "2026-01-01",
        "Pavimentacao"
    ),

    (
        "FC-MUR",
        "CO",
        "Muros e Cercamentos",
        "INVIAS",
        "Obras Externas",
        350,
        650,
        "m²",
        "COP",
        "2026-01-01",
        "Muros"
    ),

    (
        "EST-COB",
        "CO",
        "Coberturas Metalicas",
        "CAMACOL",
        "Coberturas",
        700,
        1100,
        "m²",
        "COP",
        "2026-01-01",
        "Coberturas metalicas"
    ),

    (
        "OC-DIQ",
        "CO",
        "Diques e Contencoes",
        "INVIAS",
        "Obras Hidraulicas",
        500,
        950,
        "m³",
        "COP",
        "2026-01-01",
        "Diques"
    )

]

cursor.executemany(
    """
    INSERT INTO custos_normativos
    (
        tipologia,
        pais,
        classe_tecnica,
        fonte,
        categoria_normativa,
        faixa_min,
        faixa_max,
        unidade,
        moeda,
        data_referencia,
        observacoes
    )
    VALUES
    (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    dados
)

conn.commit()

print(
    f"{cursor.rowcount} registros inseridos."
)

conn.close()