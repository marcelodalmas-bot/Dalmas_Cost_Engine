import sqlite3


DB = "dalmas.db"


def coluna_existe(cursor, tabela, coluna):

    cursor.execute(
        f"PRAGMA table_info({tabela})"
    )

    colunas = [

        row[1]

        for row in cursor.fetchall()

    ]

    return coluna in colunas


def adicionar_coluna(
    cursor,
    tabela,
    coluna,
    definicao
):

    if not coluna_existe(
        cursor,
        tabela,
        coluna
    ):

        cursor.execute(
            f"""
            ALTER TABLE {tabela}
            ADD COLUMN {coluna}
            {definicao}
            """
        )

        print(
            f"[OK] Coluna criada: {coluna}"
        )

    else:

        print(
            f"[EXISTE] {coluna}"
        )


def main():

    print()
    print("=" * 60)
    print("MIGRAÇÃO VISION COST AGENT")
    print("=" * 60)

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    # ====================================
    # INTELIGENCIA_CUSTOS
    # ====================================

    print()
    print("Tabela: inteligencia_custos")

    adicionar_coluna(
        cursor,
        "inteligencia_custos",
        "foto_encontrada",
        "INTEGER DEFAULT 0"
    )

    adicionar_coluna(
        cursor,
        "inteligencia_custos",
        "classe_visual",
        "TEXT"
    )

    adicionar_coluna(
        cursor,
        "inteligencia_custos",
        "caminho_foto",
        "TEXT"
    )

    adicionar_coluna(
        cursor,
        "inteligencia_custos",
        "score_visual",
        "REAL DEFAULT 0"
    )

    adicionar_coluna(
        cursor,
        "inteligencia_custos",
        "modelo_visual",
        "TEXT"
    )

    adicionar_coluna(
        cursor,
        "inteligencia_custos",
        "validacao_visual",
        "TEXT"
    )

    # ====================================
    # FOTOLOG
    # ====================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS analisacoes_visuais
        (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            patrimonio TEXT NOT NULL,

            caminho_foto TEXT,

            classe_visual TEXT,

            confianca_visual REAL,

            modelo TEXT,

            data_analise TIMESTAMP

            DEFAULT CURRENT_TIMESTAMP

        )
        """
    )

    print(
        "[OK] Tabela analisacoes_visuais"
    )

    conn.commit()

    conn.close()

    print()
    print("=" * 60)
    print("MIGRAÇÃO CONCLUÍDA")
    print("=" * 60)


if __name__ == "__main__":

    main()