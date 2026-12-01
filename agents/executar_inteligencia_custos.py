import sqlite3

from cost_intelligence_agent import (
    CostIntelligenceAgent
)

DB = "../dalmas.db"

agent = CostIntelligenceAgent(
    banco=DB
)

conn = sqlite3.connect(DB)

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio
FROM patrimonios
ORDER BY patrimonio
""")

patrimonios = cursor.fetchall()

conn.close()

total = len(patrimonios)

processados = 0
erros = 0

print()
print("=" * 60)
print("EXECUTANDO COST INTELLIGENCE AGENT")
print("=" * 60)
print()

for registro in patrimonios:

    patrimonio = registro[0]

    try:

        resultado = agent.avaliar(
            patrimonio
        )

        if resultado:

            processados += 1

            print(
                f"[OK] {patrimonio}"
            )

    except Exception as erro:

        erros += 1

        print(
            f"[ERRO] {patrimonio}"
        )

        print(erro)

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUÍDO")
print("=" * 60)

print(
    f"Patrimônios encontrados : {total}"
)

print(
    f"Processados             : {processados}"
)

print(
    f"Erros                   : {erros}"
)

print("=" * 60)