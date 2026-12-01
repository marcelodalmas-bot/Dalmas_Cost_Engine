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
    PieChart,
    BarChart,
    Reference
)

# =================================================
# LEITURA SQLITE
# =================================================

conn = sqlite3.connect("dalmas.db")

total = pd.read_sql_query(
    """
    SELECT COUNT(*) total
    FROM classificacoes
    """,
    conn
)["total"][0]

revisao = pd.read_sql_query(
    """
    SELECT COUNT(*) total
    FROM classificacoes
    WHERE tipologia_encontrada='REVISAO_MANUAL'
    """,
    conn
)["total"][0]

classificados = total - revisao

cobertura = round(
    (classificados / total) * 100,
    2
)

tipologias = pd.read_sql_query(
    """
    SELECT
        tipologia_encontrada,
        COUNT(*) quantidade
    FROM classificacoes
    GROUP BY tipologia_encontrada
    ORDER BY quantidade DESC
    """,
    conn
)

pendencias = pd.read_sql_query(
    """
    SELECT
        patrimonio,
        descricao_original
    FROM classificacoes
    WHERE tipologia_encontrada='REVISAO_MANUAL'
    ORDER BY patrimonio
    """,
    conn
)

revisoes = pd.read_sql_query(
    """
    SELECT *
    FROM revisoes_humanas
    """,
    conn
)

conn.close()

# =================================================
# EXCEL BASE
# =================================================

arquivo = "PAINEL_DALMAS_COST_ENGINE.xlsx"

with pd.ExcelWriter(
    arquivo,
    engine="openpyxl"
) as writer:

    pd.DataFrame({
        "Indicador": [
            "Total Processado",
            "Classificados",
            "Revisão Manual",
            "Cobertura (%)"
        ],
        "Valor": [
            total,
            classificados,
            revisao,
            cobertura
        ]
    }).to_excel(
        writer,
        sheet_name="Indicadores",
        index=False
    )

    tipologias.to_excel(
        writer,
        sheet_name="Tipologias",
        index=False
    )

    pendencias.to_excel(
        writer,
        sheet_name="Pendencias",
        index=False
    )

    revisoes.to_excel(
        writer,
        sheet_name="RevisoesHumanas",
        index=False
    )

# =================================================
# FORMATAÇÃO
# =================================================

wb = load_workbook(arquivo)

if "Dashboard" in wb.sheetnames:
    del wb["Dashboard"]

dashboard = wb.create_sheet(
    "Dashboard",
    0
)

# =================================================
# CORES
# =================================================

AZUL = "1F4E78"
VERDE = "70AD47"
AMARELO = "FFC000"
VERMELHO = "C00000"
CINZA = "F3F3F3"

borda = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

# =================================================
# TÍTULO
# =================================================

dashboard.merge_cells("A1:N2")

titulo = dashboard["A1"]

titulo.value = "DALMAS COST ENGINE"

titulo.font = Font(
    size=20,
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

dashboard["A3"] = "Dashboard Executivo Patrimonial"

dashboard["A3"].font = Font(
    italic=True,
    size=11
)

# =================================================
# STATUS
# =================================================

if cobertura >= 95:
    status = "META ATINGIDA"
    cor_status = VERDE

elif cobertura >= 90:
    status = "EM EVOLUÇÃO"
    cor_status = AMARELO

else:
    status = "ABAIXO DA META"
    cor_status = VERMELHO

# =================================================
# CARDS
# =================================================

cards = [

    ("A6", "PROCESSADOS", total, AZUL),

    ("E6", "CLASSIFICADOS", classificados, VERDE),

    ("I6", "REV. MANUAL", revisao, VERMELHO),

    ("M6", "COBERTURA", f"{cobertura:.2f}%", AMARELO)
]

for posicao, titulo_card, valor, cor in cards:

    dashboard[posicao] = titulo_card

    dashboard[posicao].font = Font(
        bold=True,
        color="FFFFFF"
    )

    dashboard[posicao].fill = PatternFill(
        "solid",
        fgColor=cor
    )

    dashboard[posicao].alignment = Alignment(
        horizontal="center"
    )

    dashboard[posicao].border = borda

    coluna = dashboard[posicao].column

    linha = dashboard[posicao].row

    dashboard.merge_cells(
        start_row=linha + 1,
        start_column=coluna,
        end_row=linha + 2,
        end_column=coluna + 1
    )

    valor_cell = dashboard.cell(
        linha + 1,
        coluna
    )

    valor_cell.value = valor

    valor_cell.font = Font(
        size=18,
        bold=True
    )

    valor_cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    valor_cell.fill = PatternFill(
        "solid",
        fgColor=CINZA
    )

# =================================================
# META
# =================================================

dashboard["A11"] = "META"

dashboard["B11"] = "95%"

dashboard["D11"] = "STATUS"

dashboard["E11"] = status

dashboard["E11"].fill = PatternFill(
    "solid",
    fgColor=cor_status
)

dashboard["E11"].font = Font(
    bold=True
)

# =================================================
# GRÁFICO PIZZA
# =================================================

ws_ind = wb["Indicadores"]

pie = PieChart()

pie.title = "Cobertura"

labels = Reference(
    ws_ind,
    min_col=1,
    min_row=2,
    max_row=3
)

data = Reference(
    ws_ind,
    min_col=2,
    min_row=2,
    max_row=3
)

pie.add_data(data)

pie.set_categories(labels)

pie.height = 10
pie.width = 12

dashboard.add_chart(
    pie,
    "A14"
)

# =================================================
# GRÁFICO BARRAS
# =================================================

ws_tip = wb["Tipologias"]

bar = BarChart()

bar.type = "bar"

bar.title = "Tipologias Encontradas"

data = Reference(
    ws_tip,
    min_col=2,
    min_row=1,
    max_row=len(tipologias) + 1
)

cats = Reference(
    ws_tip,
    min_col=1,
    min_row=2,
    max_row=len(tipologias) + 1
)

bar.add_data(
    data,
    titles_from_data=True
)

bar.set_categories(cats)

bar.height = 10
bar.width = 18

dashboard.add_chart(
    bar,
    "H14"
)

# =================================================
# LARGURA COLUNAS
# =================================================

for col in "ABCDEFGHIJKLMN":
    dashboard.column_dimensions[col].width = 16

# =================================================
# RODAPÉ
# =================================================

dashboard["A33"] = f"Cobertura Atual: {cobertura:.2f}%"
dashboard["A34"] = "Meta Estratégica: 95%"
dashboard["A35"] = f"Pendências: {revisao}"
dashboard["A36"] = f"Status: {status}"

dashboard["A33"].font = Font(bold=True)
dashboard["A34"].font = Font(bold=True)
dashboard["A35"].font = Font(bold=True)
dashboard["A36"].font = Font(bold=True)

# =================================================
# SALVA
# =================================================

wb.save(arquivo)

print()
print("=" * 60)
print("PAINEL EXECUTIVO GERADO COM SUCESSO")
print(arquivo)
print("=" * 60)