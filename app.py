from inventory.extractor import extract_assets
from classification.classifier import classify_assets
from audit.audit import save_audit
from excel.writer import export_excel

def main():

    pdf_file = "inventario.pdf"

    assets = extract_assets(pdf_file)

    classified = classify_assets(assets)

    save_audit(classified)

    export_excel(classified)

    print("Processamento concluído")


if __name__ == "__main__":
    main()