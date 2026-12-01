import sqlite3

conn = sqlite3.connect("dalmas_v4.db")

cur = conn.cursor()

cur.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
ORDER BY name
""")

print("\nTABELAS:\n")

for row in cur.fetchall():
    print(row[0])

print("\nINTEGRIDADE:\n")

print(
    conn.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]
)

conn.close()