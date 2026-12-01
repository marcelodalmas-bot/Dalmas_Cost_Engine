import sqlite3

conn = sqlite3.connect("dalmas.db")

dados = [

    # Portaria
    ("GARITA", "ED-ADM"),
    ("RECEPCION", "ED-ADM"),
    ("SEGURIDAD", "ED-ADM"),

    # Pavimentação
    ("PAVIMENTACION", "PV-CON"),
    ("ESTACIONAMIENTO", "PV-CON"),
    ("PASEO DE HORMIGON", "PV-CON"),

    # Cercas
    ("CERCA", "FC-MUR"),
    ("CERRAMIENTO", "FC-MUR"),
    ("MALLA METALICA", "FC-MUR"),

    # Diques
    ("DIQUE", "OC-DIQ"),
    ("CONTENCION", "OC-DIQ"),

    # Caldeiras
    ("CALDERA", "IE-CAL"),
    ("CALDERAS", "IE-CAL"),

    # Compressores
    ("COMPRESOR", "IE-COM"),
    ("COMPRESORES", "IE-COM"),

    # Bombas
    ("BOMBA", "IE-BOM"),
    ("INCENDIOS", "IE-BOM"),

    # CCM
    ("CCM", "IE-CCM"),
    ("CENTRO DE CONTROL DE MOTORES", "IE-CCM"),

    # Logística
    ("ACOPIO", "ED-LOG"),

    # Engenharia
    ("INGENIERIA", "ED-ADM"),

    # Serviços
    ("PROVEEDORES", "ED-ADM"),
    ("SERVICIOS", "ED-ADM"),

    # Coberturas
    ("CUBIERTA", "EST-COB")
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

print(
    f"{cursor.rowcount} palavras-chave adicionadas."
)

conn.close()