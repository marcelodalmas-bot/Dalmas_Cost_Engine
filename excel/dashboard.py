from app.excel.styles import TITLE_FONT
from app.excel.styles import HEADER_FILL
from app.excel.styles import HEADER_FONT


def create_dashboard(
    wb,
    total_rows
):

    ws = wb.active

    ws.title = "Dashboard"

    ws["A1"] = (
        "DALMAS V5 MVP"
    )

    ws["A1"].font = TITLE_FONT

    ws["A4"] = "Indicador"
    ws["B4"] = "Valor"

    ws["A4"].fill = HEADER_FILL
    ws["B4"].fill = HEADER_FILL

    ws["A4"].font = HEADER_FONT
    ws["B4"].font = HEADER_FONT

    ws["A5"] = "Total"

    ws["B5"] = (
        f"=COUNTA(BASE_TESTES!A5:A{total_rows})"
    )

    ws["A6"] = "Aprovados"

    ws["B6"] = (
        '=COUNTIF(BASE_TESTES!I:I,"Aprovado")'
    )

    ws["A7"] = "Execução"

    ws["B7"] = (
        '=COUNTIF(BASE_TESTES!I:I,"Em Execução")'
    )

    ws["A8"] = "Não Iniciado"

    ws["B8"] = (
        '=COUNTIF(BASE_TESTES!I:I,"Não Iniciado")'
    )

    ws["A9"] = "Reprovados"

    ws["B9"] = (
        '=COUNTIF(BASE_TESTES!I:I,"Reprovado")'
    )

    ws["A10"] = "Bloqueados"

    ws["B10"] = (
        '=COUNTIF(BASE_TESTES!I:I,"Bloqueado")'
    )

    return ws