import sqlite3

conn = sqlite3.connect("dalmas.db")

cursor = conn.cursor()

cursor.execute("""
SELECT COUNT(*)
FROM patrimonios
""")

print(
    "Patrimonios:",
    cursor.fetchone()[0]
)

cursor.execute("""
SELECT COUNT(*)
FROM avaliacoes
""")

print(
    "Avaliacoes:",
    cursor.fetchone()[0]
)

conn.close()