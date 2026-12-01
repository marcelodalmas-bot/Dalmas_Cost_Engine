from openpyxl.worksheet.table import Table
from openpyxl.worksheet.table import TableStyleInfo

from app.constants import TESTES
from app.excel.styles import TITLE_FONT
from app.excel.styles import HEADER_FILL
from app.excel.styles import HEADER_FONT


def create_base_testes(wb):

    ws = wb.create_sheet(
        "BASE_TESTES"
    )

    ws["A1"] = (
        "BASE CENTRAL DE TESTES"
    )

    ws["A1"].font = TITLE_FONT

    headers = [

        "ID",
        "Fase",
        "Cenário",
        "Resultado Esperado",
        "Criticidade",
        "Prioridade",
        "Responsável",
        "Evidência",
        "Status"

    ]

    for col, h in enumerate(
        headers,
        start=1
    ):

        c = ws.cell(
            4,
            col,
            h
        )

        c.fill = HEADER_FILL
        c.font = HEADER_FONT

    row = 5

    for teste in TESTES:

        ws.cell(row,1,teste[0])
        ws.cell(row,2,teste[1])
        ws.cell(row,3,teste[2])
        ws.cell(row,4,teste[3])
        ws.cell(row,5,teste[4])
        ws.cell(row,6,teste[4])
        ws.cell(row,9,"Não Iniciado")

        row += 1

    end_row = row - 1

    tabela = Table(
        displayName="tbl_Testes",
        ref=f"A4:I{end_row}"
    )

    style = TableStyleInfo(
        name="TableStyleMedium2",
        showRowStripes=True
    )

    tabela.tableStyleInfo = style

    ws.add_table(tabela)

    return ws, end_row