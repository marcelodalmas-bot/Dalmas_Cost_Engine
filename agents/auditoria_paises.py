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

print("\nINTELIGENCIA_CUSTOS_V4\n")

for row in cur.execute("""
SELECT
    pais,
    moeda,
    COUNT(*)
FROM inteligencia_custos_v4
GROUP BY pais, moeda
ORDER BY pais
"""):
    print(row)

print("\nPATRIMONIOS\n")

for row in cur.execute("""
SELECT
    pais,
    moeda_local,
    COUNT(*)
FROM patrimonios
GROUP BY pais, moeda_local
ORDER BY pais
"""):
    print(row)

conn.close()