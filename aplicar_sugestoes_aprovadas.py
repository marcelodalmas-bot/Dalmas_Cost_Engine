import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

# SUGESTÕES APROVADAS PELO ESPECIALISTA

novas_regras = [

    ("POSTE", "IE-ILU"),
    ("POSTES", "IE-ILU"),

    # Descomente somente quando tiver certeza

    # ("TANQUE", "OC-DIQ"),
    # ("TANQUES", "OC-DIQ"),

    # ("RECHAZO", "ED-IND")
]

adicionadas = 0

for palavra, tipologia in novas_regras:

    cursor.execute(
        """
        SELECT id
        FROM palavras_chave
        WHERE palavra_chave = ?
        """,
        (palavra,)
    )

    existe = cursor.fetchone()

    if existe:
        print(f"Já existe: {palavra}")
        continue

    cursor.execute(
        """
        INSERT INTO palavras_chave
        (
            palavra_chave,
            codigo_tipologia
        )
        VALUES
        (?, ?)
        """,
        (
            palavra,
            tipologia
        )
    )

    adicionadas += 1

    print(
        f"Adicionada: {palavra} -> {tipologia}"
    )

conn.commit()
conn.close()

print()
print(f"Total adicionadas: {adicionadas}")