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

from cost_interpreter import CostInterpreter
from norm_engine import NormEngine
from confidence_engine import ConfidenceEngine
from cost_explainer import CostExplainer


class CostIntelligenceAgent:

    def __init__(
        self,
        banco=str(DATABASE_PATH)
    ):

        self.banco = banco

        self.interpreter = CostInterpreter()

        self.norm_engine = NormEngine(
            banco=banco
        )

        self.confidence_engine = (
            ConfidenceEngine()
        )

        self.explainer = (
            CostExplainer()
        )

    # ====================================
    # BUSCA PATRIMÔNIO
    # ====================================

    def obter_patrimonio(
        self,
        patrimonio
    ):

        conn = sqlite3.connect(
            self.banco
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT

                patrimonio,
                descricao,
                area,
                unidade,
                tipologia

            FROM patrimonios

            WHERE patrimonio = ?
            """,
            (patrimonio,)
        )

        resultado = cursor.fetchone()

        conn.close()

        return resultado

    # ====================================
    # CUSTO SUGERIDO
    # ====================================

    def calcular_custo_sugerido(
        self,
        normativa
    ):

        if not normativa:

            return (
                None,
                None,
                None
            )

        minimo = normativa.get(
            "faixa_min"
        )

        maximo = normativa.get(
            "faixa_max"
        )

        if (
            minimo is None
            or
            maximo is None
        ):

            return (
                minimo,
                maximo,
                None
            )

        sugerido = (
            minimo + maximo
        ) / 2

        return (
            minimo,
            maximo,
            round(
                sugerido,
                2
            )
        )

    # ====================================
    # SALVAR
    # ====================================

    def salvar(
        self,
        patrimonio,
        tipologia,
        custo_min,
        custo_max,
        custo_sugerido,
        confianca,
        normativa,
        justificativa
    ):

        conn = sqlite3.connect(
            self.banco
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM inteligencia_custos
            WHERE patrimonio = ?
            """,
            (patrimonio,)
        )

        cursor.execute(
            """
            INSERT INTO inteligencia_custos
            (
                patrimonio,
                tipologia,
                custo_min,
                custo_max,
                custo_sugerido,
                confianca,
                fonte_principal,
                classe_tecnica,
                justificativa,
                score_texto,
                score_imagem,
                score_norma
            )
            VALUES
            (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                patrimonio,
                tipologia,
                custo_min,
                custo_max,
                custo_sugerido,
                confianca["confianca_final"],
                normativa.get("fonte")
                if normativa
                else None,
                normativa.get("classe_tecnica")
                if normativa
                else None,
                justificativa,
                confianca["score_texto"],
                confianca["score_imagem"],
                confianca["score_norma"]
            )
        )

        conn.commit()

        conn.close()

    # ====================================
    # AVALIAÇÃO
    # ====================================

    def avaliar(
        self,
        patrimonio
    ):

        ativo = self.obter_patrimonio(
            patrimonio
        )

        if not ativo:

            return None

        (
            patrimonio,
            descricao,
            area,
            unidade,
            tipologia
        ) = ativo

        interpretacao = (
            self.interpreter.analisar(
                descricao=descricao,
                tipologia=tipologia,
                area=area,
                unidade=unidade
            )
        )

        normativa = (
            self.norm_engine.analisar(
                tipologia
            )
        )

        (
            custo_min,
            custo_max,
            custo_sugerido
        ) = self.calcular_custo_sugerido(
            normativa
        )

        confianca = (
            self.confidence_engine.calcular(
                interpretacao,
                normativa
            )
        )

        justificativa = (
            self.explainer.gerar(
                patrimonio=patrimonio,
                interpretacao=interpretacao,
                normativa=normativa,
                confianca=confianca,
                custo_min=custo_min,
                custo_max=custo_max,
                custo_sugerido=custo_sugerido
            )
        )

        self.salvar(
            patrimonio,
            tipologia,
            custo_min,
            custo_max,
            custo_sugerido,
            confianca,
            normativa,
            justificativa
        )

        return {

            "patrimonio":
                patrimonio,

            "tipologia":
                tipologia,

            "classe_tecnica":
                normativa.get(
                    "classe_tecnica"
                )
                if normativa
                else None,

            "fonte":
                normativa.get(
                    "fonte"
                )
                if normativa
                else None,

            "custo_min":
                custo_min,

            "custo_max":
                custo_max,

            "custo_sugerido":
                custo_sugerido,

            "confianca":
                confianca[
                    "confianca_final"
                ]
        }


if __name__ == "__main__":

    patrimonio = input(
        "Patrimônio: "
    ).strip()

    agent = CostIntelligenceAgent()

    resultado = agent.avaliar(
        patrimonio
    )

    if resultado:

        print()
        print("=" * 60)
        print("COST INTELLIGENCE AGENT")
        print("=" * 60)

        for chave, valor in resultado.items():

            print(
                f"{chave}: {valor}"
            )

        print("=" * 60)

    else:

        print(
            "Patrimônio não encontrado."
        )