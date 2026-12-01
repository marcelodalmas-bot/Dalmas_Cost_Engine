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


ARQUIVO_SAIDA = "RELATORIO_VRN.xlsx"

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
# RESUMO
# =====================================================

total_patrimonios = len(df)

total_vrn = df["vrn"].sum()

maior_vrn = df["vrn"].max()

menor_vrn = df["vrn"].min()

vrn_medio = df["vrn"].mean()

resumo = pd.DataFrame({

    "Indicador": [

        "Total Patrimônios Avaliados",

        "Valor Total VRN",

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

# =====================================================
# FORMATAÇÃO
# =====================================================

wb = load_workbook(ARQUIVO_SAIDA)

ws_resumo = wb["Resumo"]
ws_av = wb["Avaliacoes"]

# =====================================================
# CORES
# =====================================================

AZUL = "1F4E78"
VERDE = "70AD47"
CINZA = "F3F3F3"

borda = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

# =====================================================
# DASHBOARD
# =====================================================

dash = wb.create_sheet(
    "Dashboard",
    0
)

dash.merge_cells("A1:H2")

cab = dash["A1"]

cab.value = "RELATÓRIO EXECUTIVO VRN"

cab.font = Font(
    size=20,
    bold=True,
    color="FFFFFF"
)

cab.fill = PatternFill(
    "solid",
    fgColor=AZUL
)

cab.alignment = Alignment(
    horizontal="center",
    vertical="center"
)

# =====================================================
# KPI CARDS
# =====================================================

cards = [

    ("A5", "PATRIMÔNIOS", total_patrimonios),

    ("D5", "VRN TOTAL", f"{total_vrn:,.2f}"),

    ("G5", "MAIOR VRN", f"{maior_vrn:,.2f}"),

    ("J5", "VRN MÉDIO", f"{vrn_medio:,.2f}")
]

for pos, titulo, valor in cards:

    dash[pos] = titulo

    dash[pos].font = Font(
        bold=True,
        color="FFFFFF"
    )

    dash[pos].fill = PatternFill(
        "solid",
        fgColor=AZUL
    )

    dash[pos].alignment = Alignment(
        horizontal="center"
    )

    dash[pos].border = borda

    col = dash[pos].column
    row = dash[pos].row

    dash.merge_cells(
        start_row=row + 1,
        start_column=col,
        end_row=row + 2,
        end_column=col + 1
    )

    c = dash.cell(
        row=row + 1,
        column=col
    )

    c.value = valor

    c.font = Font(
        size=16,
        bold=True
    )

    c.alignment = Alignment(
        horizontal="center"
    )

    c.fill = PatternFill(
        "solid",
        fgColor=CINZA
    )

# =====================================================
# FORMATA RESUMO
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

for col in ws_resumo.columns:

    tamanho = max(
        len(str(c.value))
        if c.value else 0
        for c in col
    )

    ws_resumo.column_dimensions[
        col[0].column_letter
    ].width = tamanho + 5

# =====================================================
# FORMATA AVALIAÇÕES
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

for linha in ws_av.iter_rows():

    for cell in linha:

        cell.border = borda

# largura automática

for col in ws_av.columns:

    tamanho = max(
        len(str(c.value))
        if c.value else 0
        for c in col
    )

    ws_av.column_dimensions[
        col[0].column_letter
    ].width = min(
        tamanho + 3,
        60
    )

# formato monetário

for row in range(
    2,
    ws_av.max_row + 1
):

    ws_av[f"F{row}"].number_format = '#,##0.00'
    ws_av[f"G{row}"].number_format = '#,##0.00'

# congelar cabeçalho

ws_av.freeze_panes = "A2"

# filtros

ws_av.auto_filter.ref = ws_av.dimensions

# =====================================================
# SALVAR
# =====================================================

wb.save(
    ARQUIVO_SAIDA
)

print()
print("=" * 60)
print("RELATÓRIO VRN GERADO COM SUCESSO")
print("=" * 60)
print(f"Arquivo: {ARQUIVO_SAIDA}")
print(f"Patrimônios avaliados: {total_patrimonios}")
print(f"VRN Total: {total_vrn:,.2f}")
print("=" * 60)
