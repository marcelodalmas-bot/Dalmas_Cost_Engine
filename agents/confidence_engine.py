class ConfidenceEngine:

    """
    Engine de confiança do Cost Intelligence Agent

    Pesos:

    Texto  = 40%
    Imagem = 40%
    Norma  = 20%
    """

    def __init__(self):

        self.peso_texto = 0.40
        self.peso_imagem = 0.40
        self.peso_norma = 0.20

    # =====================================
    # TEXTO
    # =====================================

    def score_texto(
        self,
        interpretacao
    ):

        score = 0

        if interpretacao.get("tipo"):
            score += 40

        if interpretacao.get("material"):
            score += 25

        if interpretacao.get("natureza"):
            score += 20

        if interpretacao.get("altura"):
            score += 10

        if interpretacao.get("granularidade"):
            score += 5

        return min(score, 100)

    # =====================================
    # NORMA
    # =====================================

    def score_norma(
        self,
        norma
    ):

        if not norma:
            return 0

        score = 0

        if norma.get("fonte"):
            score += 40

        if norma.get("classe_tecnica"):
            score += 30

        if norma.get("categoria"):
            score += 20

        if (
            norma.get("faixa_min")
            is not None
        ):
            score += 5

        if (
            norma.get("faixa_max")
            is not None
        ):
            score += 5

        return min(score, 100)

    # =====================================
    # IMAGEM
    # =====================================

    def score_imagem(
        self,
        visao
    ):

        if not visao:
            return 0

        confianca = visao.get(
            "confianca",
            0
        )

        if confianca <= 1:
            confianca *= 100

        return min(
            round(confianca),
            100
        )

    # =====================================
    # CÁLCULO FINAL
    # =====================================

    def calcular(
        self,
        interpretacao,
        norma,
        visao=None
    ):

        s_texto = self.score_texto(
            interpretacao
        )

        s_norma = self.score_norma(
            norma
        )

        s_imagem = self.score_imagem(
            visao
        )

        confianca = (

            s_texto * self.peso_texto +

            s_imagem * self.peso_imagem +

            s_norma * self.peso_norma

        )

        resultado = {

            "score_texto":
                round(s_texto, 2),

            "score_imagem":
                round(s_imagem, 2),

            "score_norma":
                round(s_norma, 2),

            "confianca_final":
                round(confianca, 2)
        }

        return resultado


if __name__ == "__main__":

    interpretacao = {

        "tipo": "poste",

        "material": "concreto",

        "altura": 12,

        "natureza": "iluminacao",

        "granularidade":
            "equipamento"
    }

    norma = {

        "fonte": "INVIAS",

        "classe_tecnica":
            "Iluminacao Externa",

        "categoria":
            "Infraestrutura Urbana",

        "faixa_min": 420,

        "faixa_max": 510
    }

    visao = {

        "classe_visual":
            "poste_concreto",

        "confianca": 0.91
    }

    engine = ConfidenceEngine()

    resultado = engine.calcular(

        interpretacao,

        norma,

        visao
    )

    print()

    print("=" * 60)
    print("CONFIDENCE ENGINE")
    print("=" * 60)

    for chave, valor in resultado.items():

        print(
            f"{chave}: {valor}"
        )