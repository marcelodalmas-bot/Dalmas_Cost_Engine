from pe_capeco_connectorbkup_27112026 import CapecoConnector

connector = CapecoConnector()

pdf_file = connector.download_latest_pdf()

print("\n=== PDF BAIXADO ===\n")

print(pdf_file)

print("\n✅ DOWNLOAD CONCLUÍDO")
