import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
PRAGMA table_info(fotos)
""")

print()
print("ESTRUTURA DA TABELA FOTOS")
print("-" * 40)

for row in cursor.fetchall():
    print(row)

conn.close()