from datetime import datetime


class CostExplainer:

    def gerar(
        self,
        patrimonio,
        interpretacao,
        normativa,
        confianca,
        custo_min=None,
        custo_max=None,
        custo_sugerido=None
    ):

        linhas = []

        linhas.append(
            "ANÁLISE DE INTELIGÊNCIA DE CUSTOS"
        )

        linhas.append(
            f"Patrimônio: {patrimonio}"
        )

        linhas.append("")

        # ==================================
        # INTERPRETAÇÃO
        # ==================================

        linhas.append("CLASSIFICAÇÃO")

        if interpretacao.get("tipologia"):

            linhas.append(
                f"Tipologia: {interpretacao['tipologia']}"
            )

        if interpretacao.get("tipo"):

            linhas.append(
                f"Tipo identificado: {interpretacao['tipo']}"
            )

        if interpretacao.get("material"):

            linhas.append(
                f"Material identificado: {interpretacao['material']}"
            )

        if interpretacao.get("natureza"):

            linhas.append(
                f"Natureza: {interpretacao['natureza']}"
            )

        if interpretacao.get("altura"):

            linhas.append(
                f"Altura detectada: {interpretacao['altura']} m"
            )

        linhas.append("")

        # ==================================
        # NORMA
        # ==================================

        linhas.append("REFERÊNCIA NORMATIVA")

        if normativa:

            if normativa.get("fonte"):

                linhas.append(
                    f"Fonte: {normativa['fonte']}"
                )

            if normativa.get("classe_tecnica"):

                linhas.append(
                    f"Classe Técnica: "
                    f"{normativa['classe_tecnica']}"
                )

            if normativa.get("categoria"):

                linhas.append(
                    f"Categoria: "
                    f"{normativa['categoria']}"
                )

        linhas.append("")

        # ==================================
        # CUSTO
        # ==================================

        linhas.append("ANÁLISE DE CUSTO")

        if custo_min is not None:

            linhas.append(
                f"Custo mínimo: {custo_min:,.2f}"
            )

        if custo_max is not None:

            linhas.append(
                f"Custo máximo: {custo_max:,.2f}"
            )

        if custo_sugerido is not None:

            linhas.append(
                f"Custo sugerido: {custo_sugerido:,.2f}"
            )

        linhas.append("")

        # ==================================
        # CONFIANÇA
        # ==================================

        linhas.append("CONFIANÇA")

        linhas.append(
            f"Score Texto : "
            f"{confianca.get('score_texto', 0)}"
        )

        linhas.append(
            f"Score Imagem : "
            f"{confianca.get('score_imagem', 0)}"
        )

        linhas.append(
            f"Score Norma : "
            f"{confianca.get('score_norma', 0)}"
        )

        linhas.append(
            f"Confiança Final : "
            f"{confianca.get('confianca_final', 0)}%"
        )

        linhas.append("")

        # ==================================
        # PARECER
        # ==================================

        linhas.append("PARECER")

        score = confianca.get(
            "confianca_final",
            0
        )

        if score >= 90:

            parecer = (
                "RECOMENDAÇÃO DE ALTA CONFIABILIDADE."
            )

        elif score >= 75:

            parecer = (
                "RECOMENDAÇÃO ADEQUADA PARA USO "
                "COM REVISÃO AMOSTRAL."
            )

        elif score >= 60:

            parecer = (
                "RECOMENDAÇÃO REQUER "
                "VALIDAÇÃO TÉCNICA."
            )

        else:

            parecer = (
                "RECOMENDAÇÃO COM BAIXA "
                "CONFIABILIDADE."
            )

        linhas.append(parecer)

        linhas.append("")

        linhas.append(
            f"Data da análise: "
            f"{datetime.now():%Y-%m-%d %H:%M:%S}"
        )

        return "\n".join(linhas)


if __name__ == "__main__":

    interpretacao = {

        "tipologia": "IE-ILU",

        "tipo": "poste",

        "material": "concreto",

        "altura": 12,

        "natureza": "iluminacao"
    }

    normativa = {

        "fonte": "INVIAS",

        "classe_tecnica":
            "Iluminacao Externa",

        "categoria":
            "Infraestrutura Urbana"
    }

    confianca = {

        "score_texto": 95,

        "score_imagem": 91,

        "score_norma": 100,

        "confianca_final": 94.4
    }

    explicador = CostExplainer()

    texto = explicador.gerar(

        patrimonio="14142606",

        interpretacao=interpretacao,

        normativa=normativa,

        confianca=confianca,

        custo_min=420,

        custo_max=510,

        custo_sugerido=475
    )

    print()
    print(texto)
