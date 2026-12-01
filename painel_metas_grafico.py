import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

# Totais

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

# Tipologias

cursor.execute("""
SELECT
    tipologia_encontrada,
    COUNT(*)
FROM classificacoes
GROUP BY tipologia_encontrada
ORDER BY COUNT(*) DESC
""")

tipologias = cursor.fetchall()

conn.close()

# ---------- FIGURA ----------

fig, axs = plt.subplots(
    1,
    2,
    figsize=(14, 6)
)

# GRÁFICO 1

axs[0].pie(
    [classificados, revisao_manual],
    labels=[
        "Classificados",
        "Revisão Manual"
    ],
    autopct="%1.1f%%"
)

axs[0].set_title(
    "Cobertura do Classificador"
)

# GRÁFICO 2

nomes = [x[0] for x in tipologias]
quantidades = [x[1] for x in tipologias]

axs[1].barh(
    nomes,
    quantidades
)

axs[1].set_title(
    "Tipologias Encontradas"
)

axs[1].set_xlabel(
    "Quantidade"
)

plt.tight_layout()

arquivo = "painel_metas.png"

plt.savefig(
    arquivo,
    dpi=300,
    bbox_inches="tight"
)

print(
    f"Painel gerado: {arquivo}"
)