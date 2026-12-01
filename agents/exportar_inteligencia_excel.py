import sqlite3
import sys

from pathlib import Path

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import DATABASE_PATH

import pandas as pd


ARQUIVO = (
    "INTELIGENCIA_CUSTOS_CONSOLIDADO.xlsx"
)

print()
print("=" * 60)
print("EXPORTANDO INTELIGÊNCIA DE CUSTOS")
print("=" * 60)

conn = sqlite3.connect(
    str(DATABASE_PATH)
)

sql = """
SELECT

    ic.patrimonio,

    p.descricao,

    ic.tipologia,

    ic.classe_tecnica,

    ic.fonte_principal,

    ic.custo_min,

    ic.custo_max,

    ic.custo_sugerido,

    ic.score_texto,

    ic.score_norma,

    ic.score_visual,

    ic.confianca,

    ic.foto_encontrada,

    ic.classe_visual,

    ic.caminho_foto

FROM inteligencia_custos ic

LEFT JOIN patrimonios p
    ON p.patrimonio = ic.patrimonio

ORDER BY
    ic.confianca DESC,
    ic.patrimonio
"""

df = pd.read_sql_query(
    sql,
    conn
)

conn.close()

df.to_excel(
    ARQUIVO,
    index=False
)

print()
print(
    f"Arquivo gerado: {ARQUIVO}"
)

print(
    f"Registros exportados: {len(df)}"
)

print("=" * 60)