from app.excel.workbook_builder import (
    WorkbookBuilder
)


def main():

    arquivo = (
        WorkbookBuilder()
        .build()
        .save()
    )

    print()
    print("=" * 60)
    print("DALMAS V5 MVP")
    print("=" * 60)
    print(arquivo)
    print("=" * 60)


if __name__ == "__main__":
    main()