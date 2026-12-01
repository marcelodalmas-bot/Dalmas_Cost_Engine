import sqlite3

META_COBERTURA = 95.00
META_REVISAO = 1

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT COUNT(*)
FROM classificacoes
""")

total = cursor.fetchone()[0]

cursor.execute("""
SELECT COUNT(*)
FROM classificacoes
WHERE tipologia_encontrada = 'REVISAO_MANUAL'
""")

revisao_manual = cursor.fetchone()[0]

classificados = total - revisao_manual

if total > 0:

    cobertura = (
        classificados / total
    ) * 100

else:

    cobertura = 0

print()
print("=" * 70)
print("PAINEL DE METAS - DALMAS_COST_ENGINE")
print("=" * 70)

print()
print(f"Total processado ............ {total}")
print(f"Classificados ............... {classificados}")
print(f"Revisão manual .............. {revisao_manual}")
print(f"Cobertura atual ............. {cobertura:.2f}%")

print()
print("-" * 70)

if cobertura >= META_COBERTURA:

    print(
        f"✅ Meta de cobertura atingida ({META_COBERTURA:.0f}%)"
    )

else:

    faltam = META_COBERTURA - cobertura

    print(
        f"❌ Faltam {faltam:.2f}% para atingir a meta"
    )

if revisao_manual <= META_REVISAO:

    print(
        f"✅ Meta de revisão manual atingida (<= {META_REVISAO})"
    )

else:

    excesso = revisao_manual - META_REVISAO

    print(
        f"❌ Faltam resolver {excesso} pendência(s)"
    )

print()
print("-" * 70)

cursor.execute("""
SELECT
    patrimonio,
    descricao_original
FROM classificacoes
WHERE tipologia_encontrada = 'REVISAO_MANUAL'
ORDER BY patrimonio
""")

pendencias = cursor.fetchall()

print()
print("PENDÊNCIAS")

if not pendencias:

    print("Nenhuma pendência.")

else:

    for patrimonio, descricao in pendencias:

        print()
        print(f"{patrimonio}")
        print(descricao)

conn.close()

print()
print("=" * 70)
print("FIM DO PAINEL")
print("=" * 70)