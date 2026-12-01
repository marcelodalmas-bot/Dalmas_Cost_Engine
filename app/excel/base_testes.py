from pathlib import Path
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from openpyxl.worksheet.table import Table
from openpyxl.worksheet.table import TableStyleInfo

from openpyxl.worksheet.datavalidation import DataValidation

from openpyxl.formatting.rule import FormulaRule, CellIsRule

from openpyxl.chart import (
    PieChart,
    BarChart,
    Reference
)

# =====================================================
# CONFIGURAÇÕES
# =====================================================

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

ARQUIVO = OUTPUT_DIR / "BASE_TESTES_V6.1.xlsx"
VERSAO = "6.1.0"
BUILD = datetime.now().strftime("%Y%m%d")

# =====================================================
# ESTILOS
# =====================================================

HEADER_FILL = PatternFill(
    "solid",
    fgColor="1F4E78"
)

HEADER_FONT = Font(
    color="FFFFFF",
    bold=True
)

TITLE_FONT = Font(
    size=16,
    bold=True
)

GREEN = PatternFill(
    "solid",
    fgColor="C6EFCE"
)

RED = PatternFill(
    "solid",
    fgColor="FFC7CE"
)

YELLOW = PatternFill(
    "solid",
    fgColor="FFEB9C"
)

GRAY = PatternFill(
    "solid",
    fgColor="D9D9D9"
)

PURPLE = PatternFill(
    "solid",
    fgColor="D9D2E9"
)

LIGHT_BLUE = PatternFill(
    "solid",
    fgColor="DDEBF7"
)

BLACK = PatternFill(
    "solid",
    fgColor="7F7F7F"
)

# =====================================================
# DADOS EXEMPLO
# =====================================================

TESTES = [
    (
        "T1.1",
        "Banco",
        "Integridade SQLite",
        "Retornar OK",
        "Crítica",
        "P1",
        10,
    ),
    (
        "T1.2",
        "Banco",
        "Foreign Keys",
        "Zero inconsistências",
        "Crítica",
        "P1",
        10,
    ),
    (
        "T2.1",
        "Migração",
        "Patrimônios",
        "35 registros",
        "Alta",
        "P1",
        10,
    ),
    (
        "T3.1",
        "Market Intelligence",
        "Benchmark Match",
        "100% cobertura",
        "Alta",
        "P1",
        10,
    ),
    (
    "T9.1",
    "Performance",
    "Carga 1000 ativos",
    "<30 segundos",
    "Alta",
    "P1",
    15,
),
]

# =====================================================
# WORKBOOK
# =====================================================

wb = Workbook()

ws = wb.active
ws.title = "BASE_TESTES"

# =====================================================
# TÍTULO
# =====================================================

ws["A1"] = "BASE CENTRAL DE TESTES V6.1"
ws["A1"].font = TITLE_FONT

# =====================================================
# CABEÇALHO
# =====================================================

headers = [
    "ID",
    "Fase",
    "Cenário",
    "Resultado Esperado",
    "Criticidade",
    "Prioridade",
    "Peso",
    "Executante",
    "Homologador",
    "Data Planejada",
    "Data Execução",
    "Data Homologação",
    "Versão",
    "Build",
    "Evidência",
    "Observação",
    "Defeito",
    "Link Jira",
    "Gate GoLive",
    "Pontuação",
    "Status",
]

for col, header in enumerate(headers, start=1):
    cell = ws.cell(
        row=4,
        column=col
    )

    cell.value = header
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal="center")

# =====================================================
# CARGA INICIAL
# =====================================================

row = 5

for teste in TESTES:

    ws.cell(row, 1, teste[0])
    ws.cell(row, 2, teste[1])
    ws.cell(row, 3, teste[2])
    ws.cell(row, 4, teste[3])
    ws.cell(row, 5, teste[4])
    ws.cell(row, 6, teste[5])
    ws.cell(row, 7, teste[6])

    ws.cell(row, 13, VERSAO)
    ws.cell(row, 14, BUILD)

    ws.cell(row, 19, "Obrigatório")

    ws.cell(row, 21, "Não Iniciado")

    ws.cell(
        row,
        20,
        f'=IF(U{row}="Aprovado",G{row},0)'
    )

    row += 1

ULTIMA_LINHA = row - 1

# =====================================================
# TABELA
# =====================================================

table = Table(
    displayName="tbl_Testes",
    ref=f"A4:U{ULTIMA_LINHA}"
)

table_style = TableStyleInfo(
    name="TableStyleMedium2",
    showRowStripes=True
)

table.tableStyleInfo = table_style

ws.add_table(table)

print(
    f"Tabela criada: A4:U{ULTIMA_LINHA}"
)

# =====================================================
# VALIDAÇÕES
# =====================================================

dv_status = DataValidation(
    type="list",
    formula1='"Não Iniciado,Em Execução,Aguardando Evidência,Aguardando Aprovação,Aprovado,Reprovado,Bloqueado"'
)

ws.add_data_validation(dv_status)
dv_status.add("U5:U1000")

dv_criticidade = DataValidation(
    type="list",
    formula1='"Crítica,Alta,Média,Baixa"'
)

ws.add_data_validation(dv_criticidade)
dv_criticidade.add("E5:E1000")

dv_golive = DataValidation(
    type="list",
    formula1='"Obrigatório,Importante,Opcional"'
)

ws.add_data_validation(dv_golive)
dv_golive.add("S5:S1000")

# =====================================================
# STATUS
# =====================================================

STATUS_RANGE = "U5:U1000"

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Aprovado"'],
        fill=GREEN
    )
)

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Em Execução"'],
        fill=YELLOW
    )
)

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Aguardando Evidência"'],
        fill=LIGHT_BLUE
    )
)

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Aguardando Aprovação"'],
        fill=PURPLE
    )
)

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Reprovado"'],
        fill=RED
    )
)

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Bloqueado"'],
        fill=BLACK
    )
)

ws.conditional_formatting.add(
    STATUS_RANGE,
    FormulaRule(
        formula=['$U5="Não Iniciado"'],
        fill=GRAY
    )
)

# =====================================================
# EVIDÊNCIA OBRIGATÓRIA
# =====================================================

ws.conditional_formatting.add(
    "O5:O1000",
    FormulaRule(
        formula=[
            'AND($U5="Aprovado",$O5="")'
        ],
        fill=RED
    )
)

# =====================================================
# AJUSTE DE COLUNAS
# =====================================================

for col_num in range(
    1,
    ws.max_column + 1
):

    largura = 0

    for row_num in range(
        1,
        ws.max_row + 1
    ):

        valor = ws.cell(
            row_num,
            col_num
        ).value

        if valor:
            largura = max(
                largura,
                len(str(valor))
            )

    ws.column_dimensions[
        get_column_letter(col_num)
    ].width = min(
        largura + 5,
        45
    )

# =====================================================
# VISUAL
# =====================================================

ws.freeze_panes = "A5"


# =====================================================
# DASHBOARD
# =====================================================

dash = wb.create_sheet("DASHBOARD")

# =====================================================
# MÉTRICAS
# =====================================================

metricas = wb.create_sheet("METRICAS")

metricas["A1"] = "Indicador"
metricas["B1"] = "Valor"

for cell in ["A1", "B1"]:
    metricas[cell].fill = HEADER_FILL
    metricas[cell].font = HEADER_FONT
    metricas[cell].alignment = Alignment(
        horizontal="center"
    )

metricas["A2"] = "Total Testes"
metricas["B2"] = '=COUNTIF(BASE_TESTES!A:A,"T*")'

metricas["A3"] = "Aprovados"
metricas["B3"] = '=COUNTIF(BASE_TESTES!U:U,"Aprovado")'

metricas["A4"] = "Reprovados"
metricas["B4"] = '=COUNTIF(BASE_TESTES!U:U,"Reprovado")'

metricas["A5"] = "Bloqueados"
metricas["B5"] = '=COUNTIF(BASE_TESTES!U:U,"Bloqueado")'

metricas["A6"] = "Não Iniciado"
metricas["B6"] = '=COUNTIF(BASE_TESTES!U:U,"Não Iniciado")'

metricas["A7"] = "Em Execução"
metricas["B7"] = '=COUNTIF(BASE_TESTES!U:U,"Em Execução")'

metricas["A9"] = "Cobertura"
metricas["B9"] = '=(B2-B6)/B2'
metricas["B9"].number_format = "0%"

metricas["A10"] = "Taxa Aprovação"
metricas["B10"] = '=IF((B3+B4)=0,0,B3/(B3+B4))'
metricas["B10"].number_format = "0%"

metricas["A11"] = "Taxa Reprovação"
metricas["B11"] = '=IF((B3+B4)=0,0,B4/(B3+B4))'
metricas["B11"].number_format = "0%"

metricas["A12"] = "Defeitos"
metricas["B12"] = '=COUNTA(BASE_TESTES!Q:Q)-1'

metricas["A14"] = "GoLive"
metricas["B14"] = '=IF(AND(B9>=0.9,B4=0),"GO","NO-GO")'

dash.merge_cells("A1:F1")

dash["A1"] = "DASHBOARD DE HOMOLOGAÇÃO - V6.0.0"
dash["A1"].font = Font(
    size=18,
    bold=True,
    color="FFFFFF"
)

dash["A1"].fill = HEADER_FILL

dash["A1"].alignment = Alignment(
    horizontal="center",
    vertical="center"
)

for linha in range(3, 16):

    dash[f"A{linha}"].font = Font(
        bold=True
    )

    dash[f"B{linha}"].alignment = Alignment(
        horizontal="center"
    )

for linha in range(3, 16):

    dash[f"A{linha}"].fill = LIGHT_BLUE
    dash[f"B{linha}"].fill = PatternFill(
        "solid",
        fgColor="FFFFFF"
    )


dash.row_dimensions[1].height = 28

for linha in range(3, 16):
    dash[f"A{linha}"].font = Font(bold=True)

# =====================================================
# MÉTRICAS
# =====================================================

metricas["A2"] = "Total Testes"
metricas["B2"] = '=COUNTIF(BASE_TESTES!A:A,"T*")'

metricas["A3"] = "Aprovados"
metricas["B3"] = '=COUNTIF(BASE_TESTES!U:U,"Aprovado")'

metricas["A4"] = "Reprovados"
metricas["B4"] = '=COUNTIF(BASE_TESTES!U:U,"Reprovado")'

metricas["A5"] = "Bloqueados"
metricas["B5"] = '=COUNTIF(BASE_TESTES!U:U,"Bloqueado")'

metricas["A6"] = "Não Iniciado"
metricas["B6"] = '=COUNTIF(BASE_TESTES!U:U,"Não Iniciado")'

metricas["A7"] = "Em Execução"
metricas["B7"] = '=COUNTIF(BASE_TESTES!U:U,"Em Execução")'

metricas["A9"] = "Cobertura"
metricas["B9"] = '=(B2-B6)/B2'
metricas["B9"].number_format = "0%"

metricas["A10"] = "Taxa Aprovação"
metricas["B10"] = '=IF((B3+B4)=0,0,B3/(B3+B4))'
metricas["B10"].number_format = "0%"

metricas["A11"] = "Taxa Reprovação"
metricas["B11"] = '=IF((B3+B4)=0,0,B4/(B3+B4))'
metricas["B11"].number_format = "0%"

metricas["A12"] = "Defeitos"
metricas["B12"] = '=COUNTA(BASE_TESTES!Q:Q)-1'

metricas["A14"] = "GoLive"
metricas["B14"] = '=IF(AND(B9>=0.9,B4=0),"GO","NO-GO")'

# KPIs

dash["A3"] = "Total de Testes"
dash["B3"] = "=METRICAS!B2"

dash["A4"] = "Aprovados"
dash["B4"] = "=METRICAS!B3"

dash["A5"] = "Reprovados"
dash["B5"] = "=METRICAS!B4"

dash["A6"] = "Bloqueados"
dash["B6"] = "=METRICAS!B5"

dash["A7"] = "Em Execução"
dash["B7"] = "=METRICAS!B7"

dash["A8"] = "Score Total"
dash["B8"] = '=SUM(BASE_TESTES!T:T)'
dash["B8"].number_format = "#,##0"

dash["A10"] = "Prontidão GoLive"

dash["B10"] = (
    '=COUNTIF(BASE_TESTES!U:U,"Aprovado")/'
    '(COUNTA(BASE_TESTES!A:A)-1)'
)

dash["B10"].number_format = "0%"
dash["B10"].font = Font(
    bold=True,
    size=14
)

# =====================================================
# NOVOS KPIs V6.1.0
# =====================================================

dash["A12"] = "Cobertura"
dash["B12"] = "=METRICAS!B9"

dash["A13"] = "Taxa Aprovação"
dash["B13"] = "=METRICAS!B10"

dash["A14"] = "Defeitos"
dash["B14"] = "=METRICAS!B12"

dash["A15"] = "Go / No-Go"
dash["B15"] = "=METRICAS!B14"
dash["B15"].font = Font(
    bold=True,
    size=14
)

dash["B12"].number_format = "0%"
dash["B13"].number_format = "0%"

# =====================================================
# KPI VISUAL
# =====================================================

dash.conditional_formatting.add(
    "B10",
    CellIsRule(
        operator="greaterThanOrEqual",
        formula=["0.90"],
        fill=GREEN
    )
)

dash.conditional_formatting.add(
    "B10",
    CellIsRule(
        operator="between",
        formula=["0.70", "0.89"],
        fill=YELLOW
    )
)

dash.conditional_formatting.add(
    "B10",
    CellIsRule(
        operator="lessThan",
        formula=["0.70"],
        fill=RED
    )
)

# =====================================================
# GO / NO-GO
# =====================================================

dash.conditional_formatting.add(
    "B15",
    FormulaRule(
        formula=['$B15="GO"'],
        fill=GREEN
    )
)

dash.conditional_formatting.add(
    "B15",
    FormulaRule(
        formula=['$B15="NO-GO"'],
        fill=RED
    )
)

# =====================================================
# DADOS AUXILIARES DA PIZZA
# =====================================================

dash["H2"] = "Status"
dash["I2"] = "Quantidade"

for cell in ["H2", "I2"]:
    dash[cell].fill = HEADER_FILL
    dash[cell].font = HEADER_FONT
    dash[cell].alignment = Alignment(
        horizontal="center"
    )

dash["H3"] = "Aprovado"
dash["I3"] = '=COUNTIF(BASE_TESTES!U:U,"Aprovado")'

dash["H4"] = "Reprovado"
dash["I4"] = '=COUNTIF(BASE_TESTES!U:U,"Reprovado")'

dash["H5"] = "Bloqueado"
dash["I5"] = '=COUNTIF(BASE_TESTES!U:U,"Bloqueado")'

dash["H6"] = "Em Execução"
dash["I6"] = '=COUNTIF(BASE_TESTES!U:U,"Em Execução")'
dash["H7"] = "Não Iniciado"
dash["I7"] = '=COUNTIF(BASE_TESTES!U:U,"Não Iniciado")'

dash["H7"] = "Não Iniciado"
dash["I7"] = '=COUNTIF(BASE_TESTES!U:U,"Não Iniciado")'

# =====================================================
# GRÁFICO PIZZA
# =====================================================

labels = Reference(
    dash,
    min_col=8,
    min_row=3,
    max_row=7
)

data = Reference(
    dash,
    min_col=9,
    min_row=3,
    max_row=7
)

# =====================================================
# DADOS AUXILIARES BARRAS
# =====================================================
dash["H10"] = "Indicador"
dash["I10"] = "Valor"

for cell in ["H10", "I10"]:
    dash[cell].fill = HEADER_FILL
    dash[cell].font = HEADER_FONT
    dash[cell].alignment = Alignment(
        horizontal="center"
    )

dash["H11"] = "Score"
dash["I11"] = "=SUM(BASE_TESTES!T:T)"

dash["H12"] = "Total Testes"
dash["I12"] = '=COUNTIF(BASE_TESTES!A:A,"T*")'

# =====================================================
# AJUSTE DASHBOARD
# =====================================================

larguras = {
    "A": 25,
    "B": 15,
    "C": 5,
    "D": 15,
    "E": 15,
    "F": 15,
    "G": 10,
    "H": 18,
    "I": 15
}

for coluna, largura in larguras.items():
    dash.column_dimensions[coluna].width = largura

dash.freeze_panes = "A2"

# =====================================================
# SALVAR
# =====================================================

wb.save(ARQUIVO)

print()
print("=" * 70)
print("BASE_TESTES GERADA COM SUCESSO")
print("=" * 70)
print(f"Arquivo : {ARQUIVO}")
print(f"Versão  : {VERSAO}")
print(f"Build   : {BUILD}")
print("=" * 70)