import sqlite3
import sys

from pathlib import Path

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import DATABASE_PATH

from vision_cost_agent import VisionCostAgent


def main():

    conn = sqlite3.connect(
        str(DATABASE_PATH)
    )

    cursor = conn.cursor()

    cursor.execute(
    """
    SELECT

        ic.patrimonio,
        ic.tipologia,

        COUNT(f.id) as qtd_fotos,

        MIN(f.caminho_arquivo)

    FROM inteligencia_custos ic

    LEFT JOIN fotos f
        ON f.patrimonio = ic.patrimonio

    GROUP BY

        ic.patrimonio,
        ic.tipologia

    ORDER BY
        ic.patrimonio
    """
)
    registros = cursor.fetchall()

    vision = VisionCostAgent()

    atualizados = 0

    print()
    print("=" * 60)
    print("ATUALIZANDO CONFIANÇA VISUAL")
    print("=" * 60)

    for patrimonio, tipologia, qtd_fotos, caminho in registros:

        if not caminho:

            continue

        resultado = vision.analisar(

            patrimonio=patrimonio,

            tipo_texto=tipologia,

            foto_path=caminho
        )

        score_visual = (
            resultado["confianca"] * 100
        )

        foto_encontrada = int(
            resultado["foto_encontrada"]
        )

        classe_visual = (
            resultado["classe_visual"]
        )

        cursor.execute(
            """
            UPDATE inteligencia_custos

            SET

                foto_encontrada = ?,

                classe_visual = ?,

                caminho_foto = ?,

                score_visual = ?

            WHERE patrimonio = ?
            """,
            (
                foto_encontrada,
                classe_visual,
                caminho,
                score_visual,
                patrimonio
            )
        )

        atualizados += 1

        print(
            f"[OK] {patrimonio}"
        )

    conn.commit()

    conn.close()

    print()
    print("=" * 60)
    print("PROCESSAMENTO CONCLUÍDO")
    print("=" * 60)

    print(
        f"Ativos Atualizados: {atualizados}"
    )

    print("=" * 60)


if __name__ == "__main__":

    main()