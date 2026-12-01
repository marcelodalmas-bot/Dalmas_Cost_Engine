import sqlite3
from pathlib import Path

DB = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "dalmas_v4.db"
)

conn = sqlite3.connect(str(DB))
cur = conn.cursor()

print()
print("=" * 60)
print("CORRECAO COLOMBIA")
print("=" * 60)

cur.execute("""
UPDATE inteligencia_custos_v4
SET
    pais = 'CO',
    moeda = 'COP'
""")

cur.execute("""
UPDATE patrimonios
SET
    pais = 'CO',
    moeda_local = 'COP'
""")

conn.commit()

print("Registros atualizados.")

print()
print("INTELIGENCIA_CUSTOS_V4")

for row in cur.execute("""
SELECT DISTINCT
    pais,
    moeda
FROM inteligencia_custos_v4
"""):
    print(row)

print()
print("PATRIMONIOS")

for row in cur.execute("""
SELECT DISTINCT
    pais,
    moeda_local
FROM patrimonios
"""):
    print(row)

conn.close()

print()
print("=" * 60)
print("PROCESSAMENTO CONCLUIDO")
print("=" * 60)