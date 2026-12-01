import sqlite3
import sys

from pathlib import Path

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

DB = PROJECT_ROOT / "dalmas.db"


def calcular_confianca(

    score_texto,
    score_norma,
    score_visual

):

    return round(

        (
            score_texto * 0.40
            +
            score_visual * 0.40
            +
            score_norma * 0.20
        ),

        2
    )


def main():

    conn = sqlite3.connect(str(DB))

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            patrimonio,

            score_texto,

            score_norma,

            score_visual

        FROM inteligencia_custos
        """
    )

    registros = cursor.fetchall()

    atualizados = 0

    print()
    print("=" * 60)
    print("RECALCULANDO CONFIANÇA")
    print("=" * 60)

    for (

        patrimonio,

        score_texto,

        score_norma,

        score_visual

    ) in registros:

        score_texto = (
            score_texto or 0
        )

        score_norma = (
            score_norma or 0
        )

        score_visual = (
            score_visual or 0
        )

        nova_confianca = (
            calcular_confianca(

                score_texto,

                score_norma,

                score_visual

            )
        )

        cursor.execute(
            """
            UPDATE inteligencia_custos

            SET confianca = ?

            WHERE patrimonio = ?
            """,
            (
                nova_confianca,
                patrimonio
            )
        )

        atualizados += 1

    conn.commit()

    conn.close()

    print()
    print(
        f"Ativos Atualizados: {atualizados}"
    )

    print("=" * 60)


if __name__ == "__main__":
    main()