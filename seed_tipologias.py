import sqlite3

conn = sqlite3.connect("dalmas.db")

tipologias = [

(
    "ED-ADM",
    "Edificação Administrativa",
    "Edificación Administrativa",
    "Administrative Building",
    "EDIFICACAO"
),

(
    "ED-IND",
    "Edificação Industrial",
    "Edificación Industrial",
    "Industrial Building",
    "EDIFICACAO"
),

(
    "ED-LOG",
    "Centro Logístico",
    "Centro Logístico",
    "Logistics Center",
    "EDIFICACAO"
),

(
    "ED-FRI",
    "Edificação Refrigerada",
    "Edificación Refrigerada",
    "Refrigerated Facility",
    "EDIFICACAO"
),

(
    "IE-SUB",
    "Subestação Elétrica",
    "Subestación Eléctrica",
    "Electrical Substation",
    "INFRAESTRUTURA"
),

(
    "IH-PRK",
    "Pipe Rack",
    "Pipe Rack",
    "Pipe Rack",
    "INFRAESTRUTURA"
),

(
    "IA-PTAR",
    "Estação de Tratamento de Efluentes",
    "Planta de Tratamiento de Aguas Residuales",
    "Wastewater Treatment Plant",
    "AMBIENTAL"
)

]

cursor = conn.cursor()

cursor.executemany(
    """
    INSERT OR IGNORE INTO tipologias_master
    (
        codigo,
        nome_pt,
        nome_es,
        nome_en,
        classe
    )
    VALUES
    (?, ?, ?, ?, ?)
    """,
    tipologias
)

conn.commit()

print("Tipologias carregadas com sucesso!")

conn.close()