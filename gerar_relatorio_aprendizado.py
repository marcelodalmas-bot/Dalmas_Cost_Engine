import sqlite3


conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

# Total processado

cursor.execute("""
SELECT COUNT(*)
FROM classificacoes
""")

total = cursor.fetchone()[0]

# Revisão manual

cursor.execute("""
SELECT COUNT(*)
FROM classificacoes
WHERE tipologia_encontrada = 'REVISAO_MANUAL'
""")

revisao_manual = cursor.fetchone()[0]

# Classificados automaticamente

classificados = total - revisao_manual

# Cobertura

if total > 0:

    cobertura = (
        classificados / total
    ) * 100

else:

    cobertura = 0

print()
print("=" * 70)
print("RELATÓRIO DE DESEMPENHO")
print("=" * 70)

print()
print(f"Total processado........: {total}")
print(f"Classificados...........: {classificados}")
print(f"Revisão manual..........: {revisao_manual}")
print(f"Cobertura...............: {cobertura:.2f}%")

# Tipologias mais utilizadas

print()
print("=" * 70)
print("TIPOLOGIAS ENCONTRADAS")
print("=" * 70)

cursor.execute("""
SELECT
    tipologia_encontrada,
    COUNT(*)
FROM classificacoes
GROUP BY tipologia_encontrada
ORDER BY COUNT(*) DESC
""")

for tipologia, quantidade in cursor.fetchall():

    print(
        f"{tipologia:20} {quantidade}"
    )

# Itens pendentes

print()
print("=" * 70)
print("PENDÊNCIAS PARA REVISÃO")
print("=" * 70)

cursor.execute("""
SELECT
    patrimonio,
    descricao_original
FROM classificacoes
WHERE tipologia_encontrada = 'REVISAO_MANUAL'
ORDER BY patrimonio
""")

for patrimonio, descricao in cursor.fetchall():

    print()
    print(f"Patrimônio: {patrimonio}")
    print(f"Descrição : {descricao}")

# Revisões humanas

print()
print("=" * 70)
print("REVISÕES HUMANAS")
print("=" * 70)

cursor.execute("""
SELECT COUNT(*)
FROM revisoes_humanas
""")

total_revisoes = cursor.fetchone