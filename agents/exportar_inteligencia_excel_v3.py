from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import FormulaRule

import sqlite3
import sys
from pathlib import Path

import pandas as pd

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

ARQUIVO = "INTELIGENCIA_CUSTOS_EXECUTIVO_V3.xlsx"

# ==================================================
# LEITURA
# ==================================================

print()
print("=" * 60)
print("EXPORTANDO RELATÓRIO EXECUTIVO V3")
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

sem_foto = int(
    (
        (df["foto_encontrada"].isna())
        |
        (df["foto_encontrada"] == 0)
    ).sum()
)

cobertura_visual = round(
    (com_foto / total) * 100,
    2
) if total > 0 else 0

# ==================================================
# RESUMO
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

# ==================================================
# RANKING
# ==================================================

ranking = df.sort_values(
    by="confianca",
    ascending=False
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
inconsistencias["prioridade"] = ""

for idx in inconsistencias.index:

    motivos = []

    ativo_sem_foto = (
        pd.isna(
            inconsistencias.loc[
                idx,
                "foto_encontrada"
            ]
        )
        or
        inconsistencias.loc[
            idx,
            "foto_encontrada"
        ] == 0
    )

    sem_custo = pd.isna(
        inconsistencias.loc[
            idx,
            "custo_sugerido"
        ]
    )

    baixa_confianca = (
        inconsistencias.loc[
            idx,
            "confianca"
        ] < 40
    )

    if ativo_sem_foto:
        motivos.append(
            "Sem Foto"
        )

    if sem_custo:
        motivos.append(
            "Sem Custo Sugerido"
        )

    if baixa_confianca:
        motivos.append(
            "Baixa Confiança"
        )

    inconsistencias.loc[
        idx,
        "motivo"
    ] = " | ".join(
        motivos
    )

    if baixa_confianca and ativo_sem_foto:

        prioridade = "ALTA"

    elif baixa_confianca:

        prioridade = "ALTA"

    elif sem_custo:

        prioridade = "MEDIA"

    elif ativo_sem_foto:

        prioridade = "MEDIA"

    else:

        prioridade = "BAIXA"

    inconsistencias.loc[
        idx,
        "prioridade"
    ] = prioridade

# ==================================================
# QUALIDADE DOS DADOS
# ==================================================

qualidade = pd.DataFrame({
    "Metrica": [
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
# ==================================================
# PLANO DE AÇÃO
# ==================================================

plano_acao = inconsistencias.copy()

plano_acao["acao"] = ""

for idx in plano_acao.index:

    prioridade = plano_acao.loc[
        idx,
        "prioridade"
    ]

    motivo = str(
        plano_acao.loc[
            idx,
            "motivo"
        ]
    )

    if prioridade == "ALTA":

        plano_acao.loc[
            idx,
            "acao"
        ] = (
            "Coletar foto e revisar cadastro técnico"
        )

    elif "Sem Foto" in motivo:

        plano_acao.loc[
            idx,
            "acao"
        ] = (
            "Coletar evidência fotográfica"
        )

    elif "Sem Custo Sugerido" in motivo:

        plano_acao.loc[
            idx,
            "acao"
        ] = (
            "Revisar referência normativa"
        )

    else:

        plano_acao.loc[
            idx,
            "acao"
        ] = (
            "Revisão futura"
        )

plano_acao = plano_acao[
    [
        "patrimonio",
        "tipologia",
        "confianca",
        "prioridade",
        "motivo",
        "acao"
    ]
]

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

    ranking.to_excel(
        writer,
        sheet_name="Ranking_Confianca",
        index=False
    )

    inconsistencias.to_excel(
        writer,
        sheet_name="Inconsistencias",
        index=False
    )

    plano_acao.to_excel(
        writer,
        sheet_name="Plano_Acao",
        index=False
    )

    qualidade.to_excel(
        writer,
        sheet_name="Qualidade_Dados",
        index=False
    )

# ==================================================
# FORMATAÇÃO PLANO_ACAO
# ==================================================

wb = load_workbook(
    ARQUIVO
)

ws = wb["Plano_Acao"]

vermelho = PatternFill(
    start_color="FFC7CE",
    end_color="FFC7CE",
    fill_type="solid"
)

amarelo = PatternFill(
    start_color="FFEB9C",
    end_color="FFEB9C",
    fill_type="solid"
)

verde = PatternFill(
    start_color="C6EFCE",
    end_color="C6EFCE",
    fill_type="solid"
)

# coluna D = prioridade

ws.conditional_formatting.add(
    f"D2:D{ws.max_row}",
    FormulaRule(
        formula=['D2="ALTA"'],
        fill=vermelho
    )
)

ws.conditional_formatting.add(
    f"D2:D{ws.max_row}",
    FormulaRule(
        formula=['D2="MEDIA"'],
        fill=amarelo
    )
)

ws.conditional_formatting.add(
    f"D2:D{ws.max_row}",
    FormulaRule(
        formula=['D2="BAIXA"'],
        fill=verde
    )
)

wb.save(ARQUIVO)

# ==================================================
# RESULTADO
# ==================================================

print()
print("=" * 60)
print("RELATÓRIO EXECUTIVO V3 GERADO")
print("=" * 60)
print(f"Arquivo: {ARQUIVO}")
print(f"Ativos: {total}")
print(f"Com Foto: {com_foto}")
print(f"Sem Foto: {sem_foto}")
print(f"Cobertura Visual: {cobertura_visual}%")
print(f"Confiança Média: {confianca_media}%")
print("=" * 60)