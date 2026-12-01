import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
    patrimonio,
    tipo_foto,
    caminho_arquivo,
    tamanho_bytes
FROM fotos
ORDER BY patrimonio
""")

rows = cursor.fetchall()

print(f"Total de fotos: {len(rows)}")
print()

for row in rows:
    print(row)

conn.close()
