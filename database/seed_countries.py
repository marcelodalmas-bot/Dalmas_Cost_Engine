import sqlite3

conn = sqlite3.connect("dalmas.db")

paises = [
    ("BR", "Brasil", "pt-BR", "BRL"),
    ("CO", "Colômbia", "es", "COP"),
    ("PE", "Peru", "es", "PEN"),
    ("CL", "Chile", "es", "CLP"),
    ("EC", "Equador", "es", "USD"),
    ("BO", "Bolívia", "es", "BOB")
]

cursor = conn.cursor()

cursor.executemany(
    """
    INSERT OR IGNORE INTO paises
    (
        codigo,
        nome,
        idioma,
        moeda
    )
    VALUES
    (?, ?, ?, ?)
    """,
    paises
)

conn.commit()

print(f"{cursor.rowcount} registros inseridos.")

conn.close()