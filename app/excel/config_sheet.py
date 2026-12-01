from app.excel.styles import HEADER_FILL
from app.excel.styles import HEADER_FONT
from app.excel.styles import TITLE_FONT


def create_config_sheet(wb):

    ws = wb.create_sheet("Config")

    ws["A1"] = "Configurações"
    ws["A1"].font = TITLE_FONT

    ws["A3"] = "Status"
    ws["A3"].fill = HEADER_FILL
    ws["A3"].font = HEADER_FONT

    status = [
        "Não Iniciado",
        "Em Execução",
        "Aprovado",
        "Reprovado",
        "Bloqueado"
    ]

    for i, item in enumerate(
        status,
        start=4
    ):
        ws.cell(i, 1, item)

    return ws