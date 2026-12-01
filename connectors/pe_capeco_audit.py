"""
PE INEI IUPC Audit
"""

from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = (
    ROOT_DIR
    / "data"
    / "raw"
    / "pe_inei_iupc_normalized.csv"
)


class CapecoAudit:

    EXPECTED_AREAS = set(
        range(1, 14)
    )

    def load_csv(self):

        if not CSV_FILE.exists():

            raise FileNotFoundError(
                f"CSV não encontrado: {CSV_FILE}"
            )

        return pd.read_csv(
            CSV_FILE
        )

    def run(self):

        print(
            "\n=== AUDITORIA PE INEI IUPC ===\n"
        )

        df = self.load_csv()

        print(
            "Registros:",
            len(df)
        )

        print(
            "Colunas:",
            len(df.columns)
        )

        print(
            "\nNomes das colunas:"
        )

        print(
            list(df.columns)
        )

        areas = set(
            df["area_geografica"]
            .unique()
        )

        print(
            "\nÁreas encontradas:"
        )

        print(
            sorted(areas)
        )

        if areas == self.EXPECTED_AREAS:

            print(
                "\n✅ Áreas geográficas válidas"
            )

        else:

            print(
                "\n❌ Áreas geográficas inválidas"
            )

        codigos = (
            df["codigo"]
            .astype(str)
            .nunique()
        )

        print(
            "\nCódigos únicos:",
            codigos
        )

        nulos = (
            df["indice"]
            .isna()
            .sum()
        )

        print(
            "Índices nulos:",
            nulos
        )

        duplicados = (
            df.duplicated(
                subset=[
                    "ano",
                    "mes",
                    "codigo",
                    "area_geografica"
                ]
            ).sum()
        )

        print(
            "Duplicidades:",
            duplicados
        )

        minimo = (
            df["indice"]
            .min()
        )

        maximo = (
            df["indice"]
            .max()
        )

        print(
            "\nMenor índice:",
            minimo
        )

        print(
            "Maior índice:",
            maximo
        )

        print(
            "\n✅ Auditoria concluída"
        )


if __name__ == "__main__":

    CapecoAudit().run()
