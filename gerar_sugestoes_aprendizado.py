import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

print()
print("=" * 70)
print("SUGESTÕES DE APRENDIZADO")
print("=" * 70)

cursor.execute("""
SELECT
    patrimonio,
    descricao_original
FROM classificacoes
WHERE tipologia_encontrada = 'REVISAO_MANUAL'
ORDER BY patrimonio
""")

pendencias = cursor.fetchall()

for patrimonio, descricao in pendencias:

    print()
    print(f"Patrimônio: {patrimonio}")
    print(f"Descrição : {descricao}")

    texto = descricao.upper()

    sugestoes = []

    if "POSTE" in texto:
        sugestoes.append("POSTE -> IE-ILU")

    if "TANQUE" in texto:
        sugestoes.append("TANQUE -> OC-DIQ")

    if "RECHAZO" in texto:
        sugestoes.append("RECHAZO -> REVISAR MANUALMENTE")

    if "ACOPIO" in texto:
        sugestoes.append("ACOPIO -> ED-LOG")

    if "CALDERA" in texto:
        sugestoes.append("CALDERA -> IE-CAL")

    if not sugestoes:
        sugestoes.append(
            "Nenhuma sugestão automática"
        )

    print