import sqlite3
import sys

from pathlib import Path

import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import CellIsRule

# ==================================================
# CONFIGURAÇÃO
# ==================================================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import DATABASE_PATH

ARQUIVO = "INTELIGENCIA_CUSTOS_EXECUTIVO.xlsx"

# ==================================================
# LEITURA
# ==================================================

print()
print("=" * 60)
print("EXPORTANDO RELATÓRIO EXECUTIVO")
print("=" * 60)

conn = sqlite3.connect(
    str(DATABASE_PATH)
)

df = pd.read_sql_query(
    """
    SELECT *
    FROM inteligencia_custos
    ORDER BY confianca DESC
    """,
    conn
)

conn.close()

# ==================================================
# KPIs
# ==================================================

total = len(df)

confianca_media = round(
    df["confianca"].mean(),
    2
)

com_foto = int(
    (df["foto_encontrada"] == 1).sum()
)

sem_foto = total - com_foto

cobertura_visual = round(
    (com_foto / total) * 100,
    2
) if total > 0 else 0

# ==================================================
# ABAS
# ==================================================

resumo = pd.DataFrame({

    "Indicador": [

        "Ativos",
        "Com Foto",
        "Sem Foto",
        "Cobertura Visual (%)",
        "Confiança Média"

    ],

    "Valor": [

        total,
        com_foto,
        sem_foto,
        cobertura_visual,
        confianca_media

    ]
})

top_custos = (

    df.sort_values(
        by="custo_sugerido",
        ascending=False,
        na_position="last"
    )

    .head(20)

)

baixa_confianca = (

    df[
        df["confianca"] < 50
    ]

)

com_foto_df = (

    df[
        df["foto_encontrada"] == 1
    ]

)

# ==================================================
# INCONSISTÊNCIAS
# ==================================================

inconsistencias = df[

    (df["foto_encontrada"].fillna(0) == 0)

    |

    (df["custo_sugerido"].isna())

    |

    (df["confianca"] < 40)

].copy()

inconsistencias["motivo"] = ""

for idx in inconsistencias.index:

    motivos = []

    if (
        pd.isna(
            inconsistencias.loc[idx, "foto_encontrada"]
        )
        or
        inconsistencias.loc[idx, "foto_encontrada"] == 0
    ):
        motivos.append("Sem Foto")

    if pd.isna(
        inconsistencias.loc[idx, "custo_sugerido"]
    ):
        motivos.append(
            "Sem Custo Sugerido"
        )

    if (
        inconsistencias.loc[idx, "confianca"] < 40
    ):
        motivos.append(
            "Baixa Confiança"
        )

    inconsistencias.loc[
        idx,
        "motivo"
    ] = " | ".join(motivos)

# ==================================================
# EXPORTAÇÃO
# ==================================================

with pd.ExcelWriter(
    ARQUIVO,
    engine="openpyxl"
) as writer:

    resumo.to_excel(
        writer,
        sheet_name="Resumo_Executivo",
        index=False
    )

    df.to_excel(
        writer,
        sheet_name="Dados_Completos",
        index=False
    )

    top_custos.to_excel(
        writer,
        sheet_name="Top_Custos",
        index=False
    )

    baixa_confianca.to_excel(
        writer,
        sheet_name="Baixa_Confianca",
        index=False
    )

    com_foto_df.to_excel(
        writer,
        sheet_name="Com_Foto",
        index=False
    )

    inconsistencias.to_excel(
        writer,
        sheet_name="Inconsistencias",
        index=False
    )

# ===========