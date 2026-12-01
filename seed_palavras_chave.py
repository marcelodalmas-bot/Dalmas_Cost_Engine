import sqlite3

conn = sqlite3.connect("dalmas.db")

dados = [

    ("SUBESTACION", "IE-SUB"),
    ("SUBESTACION ELECTRICA", "IE-SUB"),

    ("PIPE RACK", "IH-PRK"),

    ("PTAR", "IA-PTAR"),
    ("PLANTA DE TRATAMIENTO DE AGUAS RESIDUALES", "IA-PTAR"),
    ("TRATAMIENTO DE AGUAS RESIDUALES", "IA-PTAR"),

    ("FABRICA", "ED-IND"),
    ("PLANTA INDUSTRIAL", "ED-IND"),

    ("LOGISTICA", "ED-LOG"),
    ("CENTRO DE DISTRIBUCION", "ED-LOG"),

    ("CAMARA FRIA", "ED-FRI"),
    ("CAVA", "ED-FRI")
]

cursor = conn.cursor()

cursor.executemany(
    """
    INSERT INTO palavras_chave
    (
        palavra_chave,
        codigo_tipologia
    )
    VALUES
    (?, ?)
    """,
    dados
)

conn.commit()

print(f"{cursor.rowcount} palavras-chave carregadas.")

conn.close()
