from pathlib import Path


class VisionCostAgent:

    def existe_foto(
        self,
        caminho
    ):

        if not caminho:
            return False

        raiz = (
            Path(__file__)
            .resolve()
            .parent
            .parent
        )

        arquivo = raiz / caminho

        return arquivo.exists()

    def analisar(
        self,
        patrimonio,
        tipo_texto=None,
        foto_path=None
    ):

        foto_encontrada = self.existe_foto(
            foto_path
        )

        if not foto_encontrada:

            return {

                "patrimonio": patrimonio,

                "foto_encontrada": False,

                "classe_visual": None,

                "confianca": 0.0
            }

        return {

            "patrimonio": patrimonio,

            "foto_encontrada": True,

            "classe_visual": tipo_texto,

            "confianca": 1.0
        }


if __name__ == "__main__":

    agent = VisionCostAgent()

    resultado = agent.analisar(

        patrimonio="14142601",

        tipo_texto="IE-SUB",

        foto_path="fotos\\14142601\\teste.jpg"
    )

    print(resultado)