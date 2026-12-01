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


class NormEngine:

    def __init__(
        self,
        banco=str(DATABASE_PATH)
    ):

        self.banco = banco

        self.fontes_padrao = {

            "ED-ADM": {

                "fonte": "DANE-ICOCED",

                "classe_tecnica":
                    "Edificacoes Administrativas",

                "categoria":
                    "Oficinas"
            },

            "ED-IND": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Edificacoes Industriais",

                "categoria":
                    "Plantas Industriais"
            },

            "ED-LOG": {

                "fonte": "DANE-ICOCED",

                "classe_tecnica":
                    "Centros Logisticos",

                "categoria":
                    "Bodegas"
            },

            "ED-FRI": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Camaras Frias",

                "categoria":
                    "Industria Refrigerada"
            },

            "IE-SUB": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Subestacao Industrial",

                "categoria":
                    "Infraestrutura Eletrica"
            },

            "IE-ILU": {

                "fonte": "INVIAS",

                "classe_tecnica":
                    "Iluminacao Externa",

                "categoria":
                    "Infraestrutura Urbana"
            },

            "IE-BOM": {

                "fonte": "INVIAS",

                "classe_tecnica":
                    "Bombas Industriais",

                "categoria":
                    "Equipamentos"
            },

            "IE-CCM": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Centro Controle Motores",

                "categoria":
                    "Infraestrutura Eletrica"
            },

            "IE-CAL": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Caldeiras",

                "categoria":
                    "Equipamentos Termicos"
            },

            "IE-COM": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Compressores",

                "categoria":
                    "Utilities"
            },

            "PV-CON": {

                "fonte": "INVIAS",

                "classe_tecnica":
                    "Pavimentacao Concreto",

                "categoria":
                    "Pavimentos"
            },

            "FC-MUR": {

                "fonte": "INVIAS",

                "classe_tecnica":
                    "Muros e Cercamentos",

                "categoria":
                    "Obras Externas"
            },

            "EST-COB": {

                "fonte": "CAMACOL",

                "classe_tecnica":
                    "Coberturas Metalicas",

                "categoria":
                    "Coberturas"
            },

            "IH-PRK": {

                "fonte": "DANE-ICOCIV",

                "classe_tecnica":
                    "Pipe Rack",

                "categoria":
                    "Infraestrutura Industrial"
            },

            "OC-DIQ": {

                "fonte": "INVIAS",

                "classe_tecnica":
                    "Diques e Contencoes",

                "categoria":
                    "Obras Hidraulicas"
            }
        }

    def buscar_faixa_normativa(
        self,
        tipologia,
        pais="CO"
    ):

        conn = sqlite3.connect(
            self.banco
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT

                classe_tecnica,

                fonte,

                categoria_normativa,

                faixa_min,

                faixa_max,

                unidade,

                moeda

            FROM custos_normativos

            WHERE tipologia = ?
              AND pais = ?

            LIMIT 1
            """,
            (
                tipologia,
                pais
            )
        )

        resultado = cursor.fetchone()

        conn.close()

        if not resultado:

            return None

        return {

            "classe_tecnica":
                resultado[0],

            "fonte":
                resultado[1],

            "categoria":
                resultado[2],

            "faixa_min":
                resultado[3],

            "faixa_max":
                resultado[4],

            "unidade":
                resultado[5],

            "moeda":
                resultado[6]
        }

    def mapear_referencia(
        self,
        tipologia
    ):

        return self.fontes_padrao.get(
            tipologia
        )

    def analisar(
        self,
        tipologia,
        pais="CO"
    ):

        normativa = self.buscar_faixa_normativa(
            tipologia,
            pais
        )

        if normativa:

            return {

                "origem": "BANCO",

                **normativa
            }

        referencia = self.mapear_referencia(
            tipologia
        )

        if referencia:

            return {

                "origem": "MAPEAMENTO",

                **referencia
            }

        return {

            "origem": "NAO_ENCONTRADO",

            "fonte": None,

            "classe_tecnica": None,

            "categoria": None
        }


if __name__ == "__main__":

    engine = NormEngine()

    exemplos = [

        "IE-SUB",

        "ED-ADM",

        "PV-CON",

        "OC-DIQ"
    ]

    for tipologia in exemplos:

        resultado = engine.analisar(
            tipologia
        )

        print()
        print("=" * 60)
        print(tipologia)

        for chave, valor in resultado.items():

            print(
                f"{chave}: {valor}"
            )