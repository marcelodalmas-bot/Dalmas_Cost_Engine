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

from openpyxl import load_workbook
from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment
)

from openpyxl.chart import (
    PieChart,
    BarChart,
    Reference
)

ARQUIVO = "DASHBOARD_INTELIGENCIA.xlsx"

print()
print("=" * 60)
print("GERANDO DASHBOARD")
print("=" * 60)

print()
print("Banco utilizado:")
print(DATABASE_PATH)

conn = sqlite3.connect(
    str(DATABASE_PATH)
)

df = pd.read_sql_query(
    """
    SELECT

        patrimonio,
        tipologia,
        custo_sugerido,
        confianca,
        fonte_principal,
        foto_encontrada

    FROM inteligencia_custos

    ORDER BY confianca DESC
    """,
    conn
)

conn.close()

total = len(df)

confianca_media = round(
    df["confianca"].mean(),
    2
)

maior_confianca = round(
    df["confianca"].max(),
    2
)

menor_confianca = round(
    df["confianca"].min(),
    2
)

qtd_fotos = int(
    df["foto_encontrada"].fillna(0).sum()
)

fontes = (
    df.groupby("fonte_principal")
      .size()
      .reset_index(name="quantidade")
)

top_custos = (
    df.sort_values(
        "custo_sugerido",
        ascending=False
    )
    .head(10)
)

baixa_confianca = (
    df[df["confianca"] < 50]
)

with pd.ExcelWriter(
    ARQUIVO,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Inteligencia",
        index=False
    )

    fontes.to_excel(
        writer,
        sheet_name="Fontes",
        index=False
    )

    top_custos.to_excel(
        writer,
        sheet_name="TopCustos",
        index=False
    )

    baixa_confianca.to_excel(
        writer,
        sheet_name="BaixaConfianca",
        index=False
    )

wb = load_workbook(ARQUIVO)

dash = wb.create_sheet(
    "Dashboard",
    0
)

dash.merge_cells("A1:H2")

dash["A1"] = (
    "COST INTELLIGENCE DASHBOARD"
)

dash["A1"].font = Font(
    size=16,
    bold=True,
    color="FFFFFF"
)

dash["A1"].fill = PatternFill(
    "solid",
    fgColor="1F4E78"
)

dash["A1"].alignment = Alignment(
    horizontal="center"
)

dash["A5"] = "ATIVOS"
dash["B5"] = total

dash["D5"] = "CONF MÉDIA"
dash["E5"] = confianca_media

dash["G5"] = "MAIOR"
dash["H5"] = maior_confianca

dash["J5"] = "MENOR"
dash["K5"] = menor_confianca

dash["A7"] = "COM FOTO"
dash["B7"] = qtd_fotos

ws_fontes = wb["Fontes"]

grafico1 = PieChart()

grafico1.title = (
    "Distribuição por Fonte"
)

dados = Reference(
    ws_fontes,
    min_col=2,
    min_row=1,
    max_row=ws_fontes.max_row
)

categorias = Reference(
    ws_fontes,
    min_col=1,
    min_row=2,
    max_row=ws_fontes.max_row
)

grafico1.add_data(
    dados,
    titles_from_data=True
)

grafico1.set_categories(
    categorias
)

dash.add_chart(
    grafico1,
    "A10"
)

ws_top = wb["TopCustos"]

grafico2 = BarChart()

grafico2.title = (
    "Top 10 Custos"
)

dados = Reference(
    ws_top,
    min_col=3,
    min_row=1,
    max_row=min(
        11,
        ws_top.max_row
    )
)

categorias = Reference(
    ws_top,
    min_col=1,
    min_row=2,
    max_row=min(
        11,
        ws_top.max_row
    )
)

grafico2.add_data(
    dados,
    titles_from_data=True
)

grafico2.set_categories(
    categorias
)

dash.add_chart(
    grafico2,
    "J10"
)

wb["Fontes"].sheet_state = "hidden"
wb["TopCustos"].sheet_state = "hidden"

wb.save(ARQUIVO)

print()
print("=" * 60)
print("DASHBOARD GERADO")
print("=" * 60)

print(
    f"Ativos: {total}"
)

print(
    f"Com Foto: {qtd_fotos}"
)

print(
    f"Confiança Média: {confianca_media}%"
)

print("=" * 60)