from openpyxl import Workbook

from app.config import OUTPUT_FILE

from app.excel.base_testes import (
    create_base_testes
)

from app.excel.dashboard import (
    create_dashboard
)

from app.excel.config_sheet import (
    create_config_sheet
)


class WorkbookBuilder:

    def __init__(self):

        self.wb = Workbook()

    def build(self):

        _, total_rows = create_base_testes(
            self.wb
        )

        create_dashboard(
            self.wb,
            total_rows
        )

        create_config_sheet(
            self.wb
        )

        self.wb.active = 0

        return self

    def save(self):

        self.wb.save(
            OUTPUT_FILE
        )

        return OUTPUT_FILE