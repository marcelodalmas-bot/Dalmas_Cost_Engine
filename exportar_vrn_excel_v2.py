import sqlite3
import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment,
    Border,
    Side
)

from openpyxl.chart import (
    BarChart,
    PieChart,
    Reference
)

ARQUIVO_SAIDA = "RELATORIO_VRN_V2.xlsx"

# =====================================================
# CONSULTA
# =====================================================

conn = sqlite3.connect("dalmas.db")

query = """
SELECT

    a.patrimonio,
    p.descricao,
    a.tipologia,
    a.quantidade,
    a.unidade,
    a.valor_unitario,
    a.vrn

FROM avaliacoes a

INNER JOIN patrimonios p
    ON a.patrimonio = p.patrimonio

ORDER BY a.vrn DESC
"""

df = pd.read_sql_query(
    query,
    conn
)

conn.close()

# =====================================================
# INDICADORES
# =====================================================

total_patrimonios = len(df)

total_vrn = df["vrn"].sum()

maior_vrn = df["vrn"].max()

menor_vrn = df["vrn"].min()

vrn_medio = df["vrn"].mean()

# Meta atual do projeto

cobertura = 91.43

# =====================================================
# DADOS DOS GRAFICOS
# =====================================================

top10 = df.nlargest(
    10,
    "vrn"
)[
    ["patrimonio", "vrn"]
]

tipologias_graf = (
    df.groupby("tipologia")
    .size()
    .reset_index(name="quantidade")
    .sort_values(
        "quantidade",
        ascending=False
    )
)

# =====================================================
# RESUMO
# =====================================================

resumo = pd.DataFrame({

    "Indicador": [

        "Total Patrimônios",

        "VRN Total",

        "Maior VRN",

        "Menor VRN",

        "VRN Médio"

    ],

    "Valor": [

        total_patrimonios,

        total_vrn,

        maior_vrn,

        menor_vrn,

        vrn_medio

    ]
})

# =====================================================
# EXPORTAÇÃO
# =====================================================

with pd.ExcelWriter(
    ARQUIVO_SAIDA,
    engine="openpyxl"
) as writer:

    resumo.to_excel(
        writer,
        sheet_name="Resumo",
        index=False
    )

    df.to_excel(
        writer,
        sheet_name="Avaliacoes",
        index=False
    )

    top10.to_excel(
        writer,
        sheet_name="Top10VRN",
        index=False
    )

    tipologias_graf.to_excel(
        writer,
        sheet_name="GrafTipologias",
        index=False
    )

# =====================================================
# WORKBOOK
# =====================================================

wb = load_workbook(ARQUIVO_SAIDA)

# Remove dashboard se existir

if "Dashboard" in wb.sheetnames:
    del wb["Dashboard"]

dash = wb.create_sheet(
    "Dashboard",
    0
)

ws_resumo = wb["Resumo"]
ws_av = wb["Avaliacoes"]
ws_top = wb["Top10VRN"]
ws_tip = wb["GrafTipologias"]

# =====================================================
# CORES
# =====================================================

AZUL = "1F4E78"
VERDE = "70AD47"
AMARELO = "FFC000"
VERMELHO = "C00000"
CINZA = "F2F2F2"

borda = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

# =====================================================
# TITULO
# =====================================================

dash.merge_cells("A1:M2")

titulo = dash["A1"]

titulo.value = "DALMAS COST ENGINE - DASHBOARD EXECUTIVO VRN"

titulo.font = Font(
    size=18,
    bold=True,
    color="FFFFFF"
)

titulo.fill = PatternFill(
    "solid",
    fgColor=AZUL
)

titulo.alignment = Alignment(
    horizontal="center",
    vertical="center"
)

# =====================================================
# STATUS META
# =====================================================

if cobertura >= 95:

    status = "META ATINGIDA"
    cor_status = VERDE

elif cobertura >= 90:

    status = "EM EVOLUCAO"
    cor_status = AMARELO

else:

    status = "ABAIXO DA META"
    cor_status = VERMELHO

# =====================================================
# KPI CARDS
# =====================================================

cards = [

    ("A5", "PATRIMONIOS", total_patrimonios),

    ("D5", "VRN TOTAL", f"{total_vrn:,.2f}"),

    ("G5", "MAIOR VRN", f"{maior_vrn:,.2f}"),

    ("J5", "VRN MEDIO", f"{vrn_medio:,.2f}")
]

for pos, rotulo, valor in cards:

    dash[pos] = rotulo

    dash[pos].fill = PatternFill(
        "solid",
        fgColor=AZUL
    )

    dash[pos].font = Font(
        bold=True,
        color="FFFFFF"
    )

    dash[pos].alignment = Alignment(
        horizontal="center"
    )

    dash[pos].border = borda

    c = dash[pos]

    col = c.column
    row = c.row

    dash.merge_cells(
        start_row=row + 1,
        start_column=col,
        end_row=row + 2,
        end_column=col + 1
    )

    valor_cell = dash.cell(
        row=row + 1,
        column=col
    )

    valor_cell.value = valor

    valor_cell.font = Font(
        size=16,
        bold=True
    )

    valor_cell.fill = PatternFill(
        "solid",
        fgColor=CINZA
    )

    valor_cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

# =====================================================
# META
# =====================================================

dash["A10"] = "COBERTURA"

dash["B10"] = f"{cobertura:.2f}%"

dash["D10"] = "META"

dash["E10"] = "95%"

dash["G10"] = "STATUS"

dash["H10"] = status

dash["H10"].fill = PatternFill(
    "solid",
    fgColor=cor_status
)

dash["H10"].font = Font(
    bold=True
)

# =====================================================
# GRÁFICO TOP 10
# =====================================================

bar = BarChart()

bar.title = "Top 10 Patrimonios por VRN"

dados = Reference(
    ws_top,
    min_col=2,
    min_row=1,
    max_row=11
)

cats = Reference(
    ws_top,
    min_col=1,
    min_row=2,
    max_row=11
)

bar.add_data(
    dados,
    titles_from_data=True
)

bar.set_categories(cats)

bar.height = 10
bar.width = 18

dash.add_chart(
    bar,
    "A14"
)

# =====================================================
# GRAFICO PIZZA
# =====================================================

pie = PieChart()

pie.title = "Distribuicao por Tipologia"

dados = Reference(
    ws_tip,
    min_col=2,
    min_row=1,
    max_row=len(tipologias_graf) + 1
)

cats = Reference(
    ws_tip,
    min_col=1,
    min_row=2,
    max_row=len(tipologias_graf) + 1
)

pie.add_data(
    dados,
    titles_from_data=True
)

pie.set_categories(cats)

pie.height = 10
pie.width = 12

dash.add_chart(
    pie,
    "J14"
)

# =====================================================
# FORMATACAO RESUMO
# =====================================================

for cell in ws_resumo[1]:

    cell.fill = PatternFill(
        "solid",
        fgColor=AZUL
    )

    cell.font = Font(
        color="FFFFFF",
        bold=True
    )

# =====================================================
# FORMATACAO AVALIACOES
# =====================================================

for cell in ws_av[1]:

    cell.fill = PatternFill(
        "solid",
        fgColor=AZUL
    )

    cell.font = Font(
        color="FFFFFF",
        bold=True
    )

for row in ws_av.iter_rows():

    for cell in row:

        cell.border = borda

for col in ws_av.columns:

    largura = max(
        len(str(c.value))
        if c.value else 0
        for c in col
    )

    ws_av.column_dimensions[
        col[0].column_letter
    ].width = min(
        largura + 3,
        60
    )

ws_av.freeze_panes = "A2"

ws_av.auto_filter.ref = ws_av.dimensions

# =====================================================
# ESCONDE ABAS AUXILIARES
# =====================================================

ws_top.sheet_state = "hidden"
ws_tip.sheet_state = "hidden"

# =====================================================
# SALVA
# =====================================================

wb.save(
    ARQUIVO_SAIDA
)

print()
print("=" * 60)
print("RELATORIO EXECUTIVO VRN V2 GERADO")
print("=" * 60)
print(f"Arquivo: {ARQUIVO_SAIDA}")
print(f"Patrimonios: {total_patrimonios}")
print(f"VRN Total: {total_vrn:,.2f}")
print("=" * 60)