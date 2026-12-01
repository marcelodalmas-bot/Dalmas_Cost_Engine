# =====================================================
# DALMAS COST ENGINE
# V5 TEST MANAGEMENT
# PARTE 1 - FUNDACAO
# =====================================================

from datetime import datetime

from openpyxl import Workbook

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

from openpyxl.worksheet.datavalidation import (
    DataValidation
)

from openpyxl.formatting.rule import (
    FormulaRule
)

from openpyxl.utils import (
    get_column_letter
)

# =====================================================
# CONFIGURACAO
# =====================================================

VERSAO = "5.0.0"

BUILD = datetime.now().strftime(
    "%Y%m%d"
)

ARQUIVO_EXCEL = (
    "DALMAS_V5_TestManagement.xlsx"
)

# =====================================================
# ESTILOS
# =====================================================

HEADER_FILL = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

HEADER_FONT = Font(
    color="FFFFFF",
    bold=True
)

TITULO_FONT = Font(
    size=16,
    bold=True
)

SUBTITULO_FONT = Font(
    size=12,
    bold=True
)

# =====================================================
# CORES STATUS
# =====================================================

COR_APROVADO = PatternFill(
    fill_type="solid",
    start_color="C6EFCE",
    end_color="C6EFCE"
)

COR_REPROVADO = PatternFill(
    fill_type="solid",
    start_color="FFC7CE",
    end_color="FFC7CE"
)

COR_EXECUCAO = PatternFill(
    fill_type="solid",
    start_color="FFEB9C",
    end_color="FFEB9C"
)

COR_NAO_INICIADO = PatternFill(
    fill_type="solid",
    start_color="D9D9D9",
    end_color="D9D9D9"
)

COR_BLOQUEADO = PatternFill(
    fill_type="solid",
    start_color="BDD7EE",
    end_color="BDD7EE"
)

# =====================================================
# BORDAS
# =====================================================

BORDA = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

# =====================================================
# DADOS BASE
# =====================================================

FASES = {

    "Banco": [

        [
            "T1.1",
            "Integridade SQLite",
            "Retornar OK",
            "Crítica"
        ],

        [
            "T1.2",
            "Foreign Keys",
            "Zero inconsistências",
            "Crítica"
        ]

    ],

    "Migração": [

        [
            "T2.1",
            "Patrimônios",
            "35 registros",
            "Alta"
        ],

        [
            "T2.2",
            "Fotos",
            "137 registros",
            "Alta"
        ],

        [
            "T2.3",
            "Inteligência",
            "35 registros",
            "Alta"
        ],

        [
            "T2.4",
            "Reprocessamento",
            "Sem duplicidade",
            "Alta"
        ]

    ],

    "Market Intelligence": [

        [
            "T3.1",
            "Benchmark Match",
            "100% cobertura",
            "Alta"
        ],

        [
            "T3.2",
            "Diferença %",
            "Valor correto",
            "Crítica"
        ],

        [
            "T3.3",
            "Score Mercado",
            "100 / 80 / 60 / 40",
            "Crítica"
        ]

    ],

    "Confidence": [

        [
            "T4.1",
            "Recalcular confiança",
            "Média correta",
            "Crítica"
        ]

    ],

    "Risk": [

        [
            "T5.1",
            "Classe A/B/C/D",
            "Classificação correta",
            "Alta"
        ],

        [
            "T5.2",
            "Criticidade",
            "Mapeamento correto",
            "Alta"
        ],

        [
            "T5.3",
            "Índice de Risco",
            "Cálculo correto",
            "Alta"
        ]

    ],

    "Dashboard": [

        [
            "T6.1",
            "KPIs",
            "Valores corretos",
            "Alta"
        ],

        [
            "T6.2",
            "Ranking",
            "Ordenação correta",
            "Alta"
        ],

        [
            "T6.3",
            "Matriz Criticidade",
            "Valores corretos",
            "Alta"
        ]

    ],

    "Relatórios": [

        [
            "T7.1",
            "Relatório Excel",
            "Sem erros",
            "Média"
        ],

        [
            "T7.2",
            "Relatório PDF",
            "Sem erros",
            "Média"
        ]

    ],

    "LATAM": [

        [
            "T8.1",
            "Países",
            "Funcionando",
            "Alta"
        ],

        [
            "T8.2",
            "Moedas",
            "Funcionando",
            "Alta"
        ]

    ],

    "Performance": [

        [
            "T9.1",
            "Carga 1000 ativos",
            "Menor que 30 segundos",
            "Alta"
        ]

    ],

    "UAT": [

        [
            "T10.1",
            "Fluxo completo",
            "Aprovado",
            "Crítica"
        ]

    ]

}

# =====================================================
# CONTADORES
# =====================================================

TOTAL_TESTES = sum(
    len(lista)
    for lista in FASES.values()
)

TOTAL_FASES = len(
    FASES
)

# =====================================================
# WORKBOOK
# =====================================================

wb = Workbook()

print("=" * 60)
print("DALMAS V5 TEST MANAGEMENT")
print("=" * 60)
print(f"Versão : {VERSAO}")
print(f"Build  : {BUILD}")
print(f"Testes : {TOTAL_TESTES}")
print(f"Fases  : {TOTAL_FASES}")
print("=" * 60)

# =====================================================
# ABA CONFIG
# =====================================================

config = wb.create_sheet("Config")

config["A1"] = "CONFIGURAÇÕES V5"
config["A1"].font = TITULO_FONT

# -----------------------------------------------------
# STATUS
# -----------------------------------------------------

config["A3"] = "STATUS"
config["A3"].fill = HEADER_FILL
config["A3"].font = HEADER_FONT

status_values = [
    "Não Iniciado",
    "Em Execução",
    "Aprovado",
    "Reprovado",
    "Bloqueado"
]

for idx, valor in enumerate(
    status_values,
    start=4
):
    config.cell(idx, 1, valor)

# -----------------------------------------------------
# PRIORIDADE
# -----------------------------------------------------

config["C3"] = "PRIORIDADE"
config["C3"].fill = HEADER_FILL
config["C3"].font = HEADER_FONT

prioridades = [
    "Crítica",
    "Alta",
    "Média",
    "Baixa"
]

for idx, valor in enumerate(
    prioridades,
    start=4
):
    config.cell(idx, 3, valor)

# -----------------------------------------------------
# CRITICIDADE
# -----------------------------------------------------

config["E3"] = "CRITICIDADE"
config["E3"].fill = HEADER_FILL
config["E3"].font = HEADER_FONT

criticidades = [
    "Crítica",
    "Alta",
    "Média",
    "Baixa"
]

for idx, valor in enumerate(
    criticidades,
    start=4
):
    config.cell(idx, 5, valor)

# -----------------------------------------------------
# IMPACTO / PROBABILIDADE
# -----------------------------------------------------

config["G3"] = "IMPACTO"
config["G3"].fill = HEADER_FILL
config["G3"].font = HEADER_FONT

config["I3"] = "PROBABILIDADE"
config["I3"].fill = HEADER_FILL
config["I3"].font = HEADER_FONT

escala_risco = [
    "Baixo",
    "Médio",
    "Alto",
    "Crítico"
]

for idx, valor in enumerate(
    escala_risco,
    start=4
):
    config.cell(idx, 7, valor)
    config.cell(idx, 9, valor)

# =====================================================
# FORMATACAO ABA CONFIG
# =====================================================

for col in range(1, 10):

    config.column_dimensions[
        get_column_letter(col)
    ].width = 20

# =====================================================
# BASE_TESTES
# =====================================================

base = wb.create_sheet("BASE_TESTES")

base["A1"] = "BASE CENTRAL DE TESTES"
base["A1"].font = TITULO_FONT

base["A2"] = "Fonte única dos dashboards"
base["A2"].font = SUBTITULO_FONT

# -----------------------------------------------------
# CABECALHO
# -----------------------------------------------------

colunas = [

    "ID",
    "Fase",
    "Cenário",
    "Resultado Esperado",
    "Criticidade",
    "Prioridade",
    "Responsável",
    "Data Execução",
    "Evidência",
    "Status"

]

for coluna, titulo in enumerate(
    colunas,
    start=1
):

    celula = base.cell(
        4,
        coluna
    )

    celula.value = titulo
    celula.fill = HEADER_FILL
    celula.font = HEADER_FONT
    celula.border = BORDA
    celula.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

# =====================================================
# CARGA INICIAL DOS TESTES
# =====================================================

linha = 5

for fase, testes in FASES.items():

    for teste in testes:

        base.cell(
            linha,
            1,
            teste[0]
        )

        base.cell(
            linha,
            2,
            fase
        )

        base.cell(
            linha,
            3,
            teste[1]
        )

        base.cell(
            linha,
            4,
            teste[2]
        )

        base.cell(
            linha,
            5,
            teste[3]
        )

        base.cell(
            linha,
            6,
            teste[3]
        )

        base.cell(
            linha,
            7,
            ""
        )

        base.cell(
            linha,
            8,
            ""
        )

        base.cell(
            linha,
            9,
            ""
        )

        base.cell(
            linha,
            10,
            "Não Iniciado"
        )

        linha += 1

ULTIMA_LINHA_TESTES = linha - 1

# =====================================================
# VALIDACOES
# =====================================================

dv_status = DataValidation(
    type="list",
    formula1='"Não Iniciado,Em Execução,Aprovado,Reprovado,Bloqueado"',
    allow_blank=False
)

dv_prioridade = DataValidation(
    type="list",
    formula1='"Crítica,Alta,Média,Baixa"',
    allow_blank=False
)

base.add_data_validation(
    dv_status
)

base.add_data_validation(
    dv_prioridade
)

dv_status.add(
    f"J5:J{ULTIMA_LINHA_TESTES + 1000}"
)

dv_prioridade.add(
    f"F5:F{ULTIMA_LINHA_TESTES + 1000}"
)

# =====================================================
# FORMATACAO CONDICIONAL STATUS
# =====================================================

faixa_status = (
    f"J5:J{ULTIMA_LINHA_TESTES + 1000}"
)

base.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['J5="Aprovado"'],
        fill=COR_APROVADO
    )
)

base.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['J5="Reprovado"'],
        fill=COR_REPROVADO
    )
)

base.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['J5="Em Execução"'],
        fill=COR_EXECUCAO
    )
)

base.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['J5="Bloqueado"'],
        fill=COR_BLOQUEADO
    )
)

base.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['J5="Não Iniciado"'],
        fill=COR_NAO_INICIADO
    )
)

# =====================================================
# TOTAIS DA BASE
# =====================================================

linha_total = ULTIMA_LINHA_TESTES + 3

base.cell(
    linha_total,
    1,
    "TOTAL TESTES"
)

base.cell(
    linha_total,
    2,
    TOTAL_TESTES
)

base.cell(
    linha_total + 1,
    1,
    "TOTAL FASES"
)

base.cell(
    linha_total + 1,
    2,
    TOTAL_FASES
)

# =====================================================
# FORMATACAO COLUNAS
# =====================================================

larguras = {

    "A": 14,
    "B": 24,
    "C": 40,
    "D": 40,
    "E": 15,
    "F": 15,
    "G": 25,
    "H": 18,
    "I": 40,
    "J": 18

}

for coluna, largura in larguras.items():

    base.column_dimensions[
        coluna
    ].width = largura

# =====================================================
# FILTROS
# =====================================================

base.auto_filter.ref = (
    f"A4:J{ULTIMA_LINHA_TESTES}"
)

# =====================================================
# CONGELAR PAINEL
# =====================================================

base.freeze_panes = "A5"

# =====================================================
# BORDAS
# =====================================================

for row in base.iter_rows(
    min_row=4,
    max_row=ULTIMA_LINHA_TESTES,
    min_col=1,
    max_col=10
):
    for cell in row:
        cell.border = BORDA

        # =====================================================
# DASHBOARD EXECUTIVO
# =====================================================

dashboard = wb.active
dashboard.title = "Dashboard"

# =====================================================
# TITULO
# =====================================================

dashboard["A1"] = "DALMAS COST ENGINE"
dashboard["A1"].font = TITULO_FONT

dashboard["A2"] = "V5 TEST MANAGEMENT"
dashboard["A2"].font = SUBTITULO_FONT

dashboard["F1"] = "VERSAO"
dashboard["G1"] = VERSAO

dashboard["F2"] = "BUILD"
dashboard["G2"] = BUILD

# =====================================================
# KPI SECTION
# =====================================================

dashboard["A4"] = "INDICADOR"
dashboard["B4"] = "VALOR"

for c in ("A4", "B4"):

    dashboard[c].fill = HEADER_FILL
    dashboard[c].font = HEADER_FONT
    dashboard[c].border = BORDA

# -----------------------------------------------------
# TESTES
# -----------------------------------------------------

dashboard["A5"] = "Total Testes"
dashboard["B5"] = f"=COUNTA(BASE_TESTES!A5:A{ULTIMA_LINHA_TESTES})"

dashboard["A6"] = "Aprovados"
dashboard["B6"] = '=COUNTIF(BASE_TESTES!J:J,"Aprovado")'

dashboard["A7"] = "Em Execução"
dashboard["B7"] = '=COUNTIF(BASE_TESTES!J:J,"Em Execução")'

dashboard["A8"] = "Não Iniciado"
dashboard["B8"] = '=COUNTIF(BASE_TESTES!J:J,"Não Iniciado")'

dashboard["A9"] = "Reprovados"
dashboard["B9"] = '=COUNTIF(BASE_TESTES!J:J,"Reprovado")'

dashboard["A10"] = "Bloqueados"
dashboard["B10"] = '=COUNTIF(BASE_TESTES!J:J,"Bloqueado")'

# -----------------------------------------------------
# KPIS
# -----------------------------------------------------

dashboard["A12"] = "Cobertura"

dashboard["B12"] = (
    '=IF(B5=0,0,B6/B5)'
)

dashboard["B12"].number_format = "0.00%"

dashboard["A13"] = "Taxa Reprovação"

dashboard["B13"] = (
    '=IF(B5=0,0,B9/B5)'
)

dashboard["B13"].number_format = "0.00%"

dashboard["A14"] = "Readiness"

dashboard["B14"] = (
    '=IF(B5=0,0,B6/B5)'
)

dashboard["B14"].number_format = "0.00%"

dashboard["A15"] = "Status Executivo"

dashboard["B15"] = (
    '=IF(B14>=0.95,'
    '"PRONTO",'
    'IF(B14>=0.70,'
    '"ATENCAO",'
    '"CRITICO"))'
)

# =====================================================
# MATRIZ POR FASE
# =====================================================

dashboard["D4"] = "FASE"
dashboard["E4"] = "TOTAL"
dashboard["F4"] = "APROVADOS"
dashboard["G4"] = "%"

for c in ("D4", "E4", "F4", "G4"):

    dashboard[c].fill = HEADER_FILL
    dashboard[c].font = HEADER_FONT
    dashboard[c].border = BORDA

linha = 5

for fase in FASES.keys():

    dashboard.cell(
        linha,
        4,
        fase
    )

    dashboard.cell(
        linha,
        5
    ).value = (
        f'=COUNTIF(BASE_TESTES!B:B,"{fase}")'
    )

    dashboard.cell(
        linha,
        6
    ).value = (
        '=COUNTIFS('
        'BASE_TESTES!B:B,D' + str(linha) +
        ',BASE_TESTES!J:J,"Aprovado")'
    )

    dashboard.cell(
        linha,
        7
    ).value = (
        f'=IF(E{linha}=0,0,F{linha}/E{linha})'
    )

    dashboard.cell(
        linha,
        7
    ).number_format = "0.00%"

    linha += 1

ULTIMA_LINHA_FASES = linha - 1

# =====================================================
# TABELA GRAFICO STATUS
# =====================================================

dashboard["J4"] = "Status"
dashboard["K4"] = "Quantidade"

dashboard["J5"] = "Aprovado"
dashboard["K5"] = '=COUNTIF(BASE_TESTES!J:J,"Aprovado")'

dashboard["J6"] = "Em Execução"
dashboard["K6"] = '=COUNTIF(BASE_TESTES!J:J,"Em Execução")'

dashboard["J7"] = "Não Iniciado"
dashboard["K7"] = '=COUNTIF(BASE_TESTES!J:J,"Não Iniciado")'

dashboard["J8"] = "Reprovado"
dashboard["K8"] = '=COUNTIF(BASE_TESTES!J:J,"Reprovado")'

dashboard["J9"] = "Bloqueado"
dashboard["K9"] = '=COUNTIF(BASE_TESTES!J:J,"Bloqueado")'

# =====================================================
# GRAFICO PIZZA
# =====================================================

grafico_status = PieChart()

grafico_status.title = (
    "Status Homologação"
)

labels = Reference(
    dashboard,
    min_col=10,
    min_row=5,
    max_row=9
)

data = Reference(
    dashboard,
    min_col=11,
    min_row=4,
    max_row=9
)

grafico_status.add_data(
    data,
    titles_from_data=True
)

grafico_status.set_categories(
    labels
)

dashboard.add_chart(
    grafico_status,
    "J12"
)

# =====================================================
# GRAFICO BARRAS POR FASE
# =====================================================

grafico_fases = BarChart()

grafico_fases.title = (
    "Progresso por Fase"
)

grafico_fases.y_axis.title = "%"
grafico_fases.x_axis.title = "Fases"

dados = Reference(
    dashboard,
    min_col=7,
    min_row=4,
    max_row=ULTIMA_LINHA_FASES
)

categorias = Reference(
    dashboard,
    min_col=4,
    min_row=5,
    max_row=ULTIMA_LINHA_FASES
)

grafico_fases.add_data(
    dados,
    titles_from_data=True
)

grafico_fases.set_categories(
    categorias
)

dashboard.add_chart(
    grafico_fases,
    "J30"
)

# =====================================================
# LEGENDA
# =====================================================

dashboard["D20"] = "LEGENDA"

dashboard["D21"] = "Aprovado"
dashboard["D22"] = "Em Execução"
dashboard["D23"] = "Não Iniciado"
dashboard["D24"] = "Reprovado"
dashboard["D25"] = "Bloqueado"

dashboard["E21"].fill = COR_APROVADO
dashboard["E22"].fill = COR_EXECUCAO
dashboard["E23"].fill = COR_NAO_INICIADO
dashboard["E24"].fill = COR_REPROVADO
dashboard["E25"].fill = COR_BLOQUEADO

# =====================================================
# FORMATACAO
# =====================================================

for col in range(1, 15):

    dashboard.column_dimensions[
        get_column_letter(col)
    ].width = 20

dashboard.freeze_panes = "A5"

dashboard.auto_filter.ref = (
    f"D4:G{ULTIMA_LINHA_FASES}"
)

# =====================================================
# GOLIVE
# =====================================================

golive = wb.create_sheet("GoLive")

golive["A1"] = "GOLIVE V5"
golive["A1"].font = TITULO_FONT

golive["A2"] = "Controle de readiness para produção"
golive["A2"].font = SUBTITULO_FONT

# =====================================================
# CABECALHO
# =====================================================

cabecalho = [
    "Critério",
    "Peso",
    "Status",
    "Score"
]

for col, titulo in enumerate(
    cabecalho,
    start=1
):

    c = golive.cell(
        4,
        col
    )

    c.value = titulo
    c.fill = HEADER_FILL
    c.font = HEADER_FONT
    c.border = BORDA
    c.alignment = Alignment(
        horizontal="center"
    )

# =====================================================
# CRITERIOS
# =====================================================

criterios = [

    ("Integridade Banco",10),
    ("Foreign Keys",5),
    ("Migração",10),
    ("Benchmark Coverage",10),
    ("Market Score",10),
    ("Market Confidence",10),
    ("Risk Engine",10),
    ("Dashboard",10),
    ("Relatórios",10),
    ("Performance",10),
    ("UAT",5)

]

linha = 5

for criterio, peso in criterios:

    golive.cell(
        linha,
        1,
        criterio
    )

    golive.cell(
        linha,
        2,
        peso
    )

    golive.cell(
        linha,
        3,
        "Não Iniciado"
    )

    golive.cell(
        linha,
        4
    ).value = (
        f'=IF(C{linha}="Aprovado",'
        f'B{linha},0)'
    )

    linha += 1

ULTIMA_LINHA_GOLIVE = linha - 1

# =====================================================
# VALIDACAO
# =====================================================

dv_golive = DataValidation(
    type="list",
    formula1='"Não Iniciado,Em Execução,Aprovado,Reprovado,Bloqueado"',
    allow_blank=False
)

golive.add_data_validation(
    dv_golive
)

dv_golive.add(
    f"C5:C{ULTIMA_LINHA_GOLIVE}"
)

# =====================================================
# FORMATACAO CONDICIONAL
# =====================================================

faixa_status = (
    f"C5:C{ULTIMA_LINHA_GOLIVE}"
)

golive.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['C5="Aprovado"'],
        fill=COR_APROVADO
    )
)

golive.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['C5="Em Execução"'],
        fill=COR_EXECUCAO
    )
)

golive.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['C5="Reprovado"'],
        fill=COR_REPROVADO
    )
)

golive.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['C5="Bloqueado"'],
        fill=COR_BLOQUEADO
    )
)

golive.conditional_formatting.add(
    faixa_status,
    FormulaRule(
        formula=['C5="Não Iniciado"'],
        fill=COR_NAO_INICIADO
    )
)

# =====================================================
# RESUMO EXECUTIVO
# =====================================================

RESUMO_LINHA = (
    ULTIMA_LINHA_GOLIVE + 3
)

golive.cell(
    RESUMO_LINHA,
    1,
    "READINESS"
)

golive.cell(
    RESUMO_LINHA,
    4,
    f"=SUM(D5:D{ULTIMA_LINHA_GOLIVE})"
)

# -----------------------------------------------------

golive.cell(
    RESUMO_LINHA + 1,
    1,
    "READINESS %"
)

golive.cell(
    RESUMO_LINHA + 1,
    4,
    (
        f"=IF("
        f"SUM(B5:B{ULTIMA_LINHA_GOLIVE})=0,"
        f"0,"
        f"SUM(D5:D{ULTIMA_LINHA_GOLIVE})/"
        f"SUM(B5:B{ULTIMA_LINHA_GOLIVE})"
        f")"
    )
)

golive.cell(
    RESUMO_LINHA + 1,
    4
).number_format = "0.00%"

# -----------------------------------------------------

golive.cell(
    RESUMO_LINHA + 2,
    1,
    "STATUS GOLIVE"
)

golive.cell(
    RESUMO_LINHA + 2,
    4,
    (
        f'=IF('
        f'D{RESUMO_LINHA+1}>=0.95,'
        f'"APTO PARA PRODUCAO",'
        f'"EM HOMOLOGACAO"'
        f')'
    )
)

# =====================================================
# KPI STATUS
# =====================================================

golive.cell(
    RESUMO_LINHA + 4,
    1,
    "Aprovados"
)

golive.cell(
    RESUMO_LINHA + 4,
    4,
    '=COUNTIF(C:C,"Aprovado")'
)

golive.cell(
    RESUMO_LINHA + 5,
    1,
    "Em Execução"
)

golive.cell(
    RESUMO_LINHA + 5,
    4,
    '=COUNTIF(C:C,"Em Execução")'
)

golive.cell(
    RESUMO_LINHA + 6,
    1,
    "Reprovados"
)

golive.cell(
    RESUMO_LINHA + 6,
    4,
    '=COUNTIF(C:C,"Reprovado")'
)

golive.cell(
    RESUMO_LINHA + 7,
    1,
    "Bloqueados"
)

golive.cell(
    RESUMO_LINHA + 7,
    4,
    '=COUNTIF(C:C,"Bloqueado")'
)

# =====================================================
# TABELA GRAFICO
# =====================================================

GRAF_LINHA = (
    RESUMO_LINHA + 12
)

golive.cell(
    GRAF_LINHA,
    1,
    "Status"
)

golive.cell(
    GRAF_LINHA,
    2,
    "Quantidade"
)

status_graf = [
    "Aprovado",
    "Em Execução",
    "Não Iniciado",
    "Reprovado",
    "Bloqueado"
]

for idx, status in enumerate(
    status_graf,
    start=1
):

    golive.cell(
        GRAF_LINHA + idx,
        1,
        status
    )

    golive.cell(
        GRAF_LINHA + idx,
        2,
        f'=COUNTIF(C:C,"{status}")'
    )

# =====================================================
# GRAFICO PIZZA
# =====================================================

grafico_golive = PieChart()

grafico_golive.title = (
    "Status GoLive"
)

labels = Reference(
    golive,
    min_col=1,
    min_row=GRAF_LINHA + 1,
    max_row=GRAF_LINHA + 5
)

dados = Reference(
    golive,
    min_col=2,
    min_row=GRAF_LINHA,
    max_row=GRAF_LINHA + 5
)

grafico_golive.add_data(
    dados,
    titles_from_data=True
)

grafico_golive.set_categories(
    labels
)

golive.add_chart(
    grafico_golive,
    "F4"
)

# =====================================================
# AJUSTES
# =====================================================

for col in range(1, 10):

    golive.column_dimensions[
        get_column_letter(col)
    ].width = 28

golive.freeze_panes = "A5"

golive.auto_filter.ref = (
    f"A4:D{ULTIMA_LINHA_GOLIVE}"
)

# =====================================================
# NOMES USADOS PELO DASHBOARD
# =====================================================

READINESS_CELL = (
    f"D{RESUMO_LINHA+1}"
)

STATUS_GOLIVE_CELL = (
    f"D{RESUMO_LINHA+2}"
)

# =====================================================
# INTEGRACAO DASHBOARD <-> GOLIVE
# =====================================================

dashboard["B14"] = (
    f"=GoLive!{READINESS_CELL}"
)

dashboard["B15"] = (
    f"=GoLive!{STATUS_GOLIVE_CELL}"
)

# =====================================================
# MATRIZ_RISCOS
# =====================================================

riscos = wb.create_sheet("Matriz_Riscos")

riscos["A1"] = "MATRIZ DE RISCOS"
riscos["A1"].font = TITULO_FONT

riscos["A2"] = "Controle de riscos da homologação"
riscos["A2"].font = SUBTITULO_FONT

cabecalho_riscos = [

    "ID",
    "Risco",
    "Impacto",
    "Probabilidade",
    "Score",
    "Classificação",
    "Mitigação",
    "Responsável",
    "Status"

]

for col, titulo in enumerate(
    cabecalho_riscos,
    start=1
):

    c = riscos.cell(
        4,
        col
    )

    c.value = titulo
    c.fill = HEADER_FILL
    c.font = HEADER_FONT
    c.border = BORDA

# =====================================================
# VALIDACOES
# =====================================================

dv_impacto = DataValidation(
    type="list",
    formula1='"Baixo,Médio,Alto,Crítico"'
)

dv_probabilidade = DataValidation(
    type="list",
    formula1='"Baixo,Médio,Alto,Crítico"'
)

dv_status_risco = DataValidation(
    type="list",
    formula1='"Aberto,Mitigado,Fechado"'
)

riscos.add_data_validation(
    dv_impacto
)

riscos.add_data_validation(
    dv_probabilidade
)

riscos.add_data_validation(
    dv_status_risco
)

dv_impacto.add("C5:C500")
dv_probabilidade.add("D5:D500")
dv_status_risco.add("I5:I500")

# =====================================================
# EXEMPLOS INICIAIS
# =====================================================

riscos_base = [

    [
        "R001",
        "Falha de migração",
        "Alto",
        "Médio",
        "",
        "",
        "Backup e rollback",
        "",
        "Aberto"
    ],

    [
        "R002",
        "Cobertura benchmark insuficiente",
        "Alto",
        "Baixo",
        "",
        "",
        "Atualizar benchmark",
        "",
        "Aberto"
    ]

]

for linha, registro in enumerate(
    riscos_base,
    start=5
):

    for coluna, valor in enumerate(
        registro,
        start=1
    ):

        riscos.cell(
            linha,
            coluna,
            valor
        )

# =====================================================
# SCORE DE RISCO
# =====================================================

mapa_valor = {
    "Baixo": 1,
    "Médio": 2,
    "Alto": 3,
    "Crítico": 4
}

for linha in range(5, 501):

    riscos.cell(
        linha,
        5
    ).value = (
        f'=IF(OR(C{linha}="",D{linha}=""),"",'
        f'IF(C{linha}="Baixo",1,IF(C{linha}="Médio",2,IF(C{linha}="Alto",3,4)))'
        f'*'
        f'IF(D{linha}="Baixo",1,IF(D{linha}="Médio",2,IF(D{linha}="Alto",3,4))))'
    )

    riscos.cell(
        linha,
        6
    ).value = (
        f'=IF(E{linha}="","",'
        f'IF(E{linha}<=4,"Baixo",'
        f'IF(E{linha}<=9,"Moderado",'
        f'IF(E{linha}<=15,"Alto","Crítico"))))'
    )

# =====================================================
# FORMATACAO CONDICIONAL
# =====================================================

riscos.conditional_formatting.add(
    "F5:F500",
    FormulaRule(
        formula=['F5="Crítico"'],
        fill=COR_REPROVADO
    )
)

riscos.conditional_formatting.add(
    "F5:F500",
    FormulaRule(
        formula=['F5="Alto"'],
        fill=COR_EXECUCAO
    )
)

riscos.conditional_formatting.add(
    "F5:F500",
    FormulaRule(
        formula=['F5="Moderado"'],
        fill=COR_BLOQUEADO
    )
)

riscos.conditional_formatting.add(
    "F5:F500",
    FormulaRule(
        formula=['F5="Baixo"'],
        fill=COR_APROVADO
    )
)

# =====================================================
# ABA AUDITORIA
# =====================================================

auditoria = wb.create_sheet("Auditoria")

auditoria["A1"] = "AUDITORIA"
auditoria["A1"].font = TITULO_FONT

auditoria["A2"] = "Rastreabilidade da homologação"
auditoria["A2"].font = SUBTITULO_FONT

cabecalho_auditoria = [

    "Data",
    "Usuário",
    "Ação",
    "Objeto",
    "Observação"

]

for col, titulo in enumerate(
    cabecalho_auditoria,
    start=1
):

    cell = auditoria.cell(
        4,
        col
    )

    cell.value = titulo
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.border = BORDA

# =====================================================
# REGISTRO INICIAL
# =====================================================

auditoria["A5"] = datetime.now().strftime(
    "%d/%m/%Y %H:%M"
)

auditoria["B5"] = "Sistema"
auditoria["C5"] = "Criação"
auditoria["D5"] = "Workbook"
auditoria["E5"] = "Estrutura inicial gerada"

# =====================================================
# FORMATACAO GLOBAL
# =====================================================

for ws in wb.worksheets:

    for coluna in range(1, 20):

        letra = get_column_letter(
            coluna
        )

        if (
            ws.column_dimensions[
                letra
            ].width is None
        ):

            ws.column_dimensions[
                letra
            ].width = 20

# =====================================================
# AJUSTES ESPECIFICOS
# =====================================================

for col in range(1, 10):

    riscos.column_dimensions[
        get_column_letter(col)
    ].width = 25

for col in range(1, 6):

    auditoria.column_dimensions[
        get_column_letter(col)
    ].width = 30

riscos.freeze_panes = "A5"
auditoria.freeze_panes = "A5"

riscos.auto_filter.ref = "A4:I500"
auditoria.auto_filter.ref = "A4:E500"

# =====================================================
# DASHBOARD - METADADOS
# =====================================================

dashboard["D28"] = "VERSÃO"
dashboard["E28"] = VERSAO

dashboard["D29"] = "BUILD"
dashboard["E29"] = BUILD

dashboard["D30"] = "DATA GERAÇÃO"
dashboard["E30"] = datetime.now().strftime(
    "%d/%m/%Y %H:%M"
)

# =====================================================
# SALVAR
# =====================================================

wb.save(
    ARQUIVO_EXCEL
)

print("=" * 60)
print("DALMAS V5 TEST MANAGEMENT")
print("=" * 60)
print(f"Arquivo : {ARQUIVO_EXCEL}")
print(f"Versão  : {VERSAO}")
print(f"Build   : {BUILD}")
print(f"Testes  : {TOTAL_TESTES}")
print("=" * 60)
print("Dashboard ............ OK")
print("BASE_TESTES .......... OK")
print("GoLive ............... OK")
print("Matriz_Riscos ........ OK")
print("Auditoria ............ OK")
print("Config ............... OK")
print("=" * 60)
print("WORKBOOK GERADO COM SUCESSO")
print("=" * 60)