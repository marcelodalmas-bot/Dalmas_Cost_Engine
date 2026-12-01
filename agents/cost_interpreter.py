import re
import unicodedata


class CostInterpreter:

    def __init__(self):

        self.materiais = {

            "CONCRETO": "concreto",
            "HORMIGON": "concreto",
            "HORMIGÓN": "concreto",

            "METALICO": "metalico",
            "METÁLICO": "metalico",
            "METALICA": "metalico",
            "METÁLICA": "metalico",

            "ACERO": "aco",
            "AÇO": "aco",

            "PVC": "pvc",

            "MADERA": "madeira",
            "MADEIRA": "madeira",

            "MALLA": "malha",

            "ALUMINIO": "aluminio",
            "ALUMÍNIO": "aluminio"
        }

        self.tipos = {

            # elétricos

            "SUBESTACION": "subestacao",
            "SUBESTAÇÃO": "subestacao",

            "POSTE": "poste",
            "POSTES": "poste",

            "BOMBA": "bomba",
            "BOMBAS": "bomba",

            "CCM": "centro_controle_motores",

            "COMPRESOR": "compressor",
            "COMPRESORA": "compressor",
            "COMPRESSOR": "compressor",

            "CALDERA": "caldeira",
            "CALDEIRA": "caldeira",

            # civis

            "DIQUE": "dique",

            "MURO": "muro",

            "CERCA": "cerca",

            "PAVIMENTO": "pavimento",
            "PAVIMENTACION": "pavimento",
            "PAVIMENTACIÓN": "pavimento",

            "ESTACIONAMIENTO": "estacionamento",

            "CUBIERTA": "cobertura",
            "COBERTURA": "cobertura",

            "EDIFICIO": "edificacao",
            "EDIFÍCIO": "edificacao",

            "OFICINA": "edificacao_administrativa",
            "OFICINAS": "edificacao_administrativa",

            "PLANTA": "planta_industrial",

            "FRIGORIFICO": "camara_fria",
            "FRIGORÍFICO": "camara_fria",

            "PIPE": "pipe_rack"
        }

    # ============================================
    # NORMALIZAÇÃO
    # ============================================

    def normalizar(self, texto):

        texto = str(texto)

        texto = texto.upper()

        texto = unicodedata.normalize(
            "NFD",
            texto
        )

        texto = "".join(

            c
            for c in texto
            if unicodedata.category(c) != "Mn"

        )

        return texto

    # ============================================
    # ALTURA
    # ============================================

    def extrair_altura(self, texto):

        padroes = [

            r'(\d+(?:[\.,]\d+)?)\s*M\s*DE\s*ALTURA',

            r'ALTURA\s*(\d+(?:[\.,]\d+)?)',

            r'(\d+(?:[\.,]\d+)?)\s*METROS',

            r'(\d+(?:[\.,]\d+)?)\s*MTS'
        ]

        for padrao in padroes:

            resultado = re.search(
                padrao,
                texto
            )

            if resultado:

                valor = resultado.group(1)

                valor = valor.replace(",", ".")

                return float(valor)

        return None

    # ============================================
    # COMPRIMENTO
    # ============================================

    def extrair_comprimento(self, texto):

        resultado = re.search(

            r'(\d+(?:[\.,]\d+)?)\s*M\b',

            texto

        )

        if resultado:

            valor = resultado.group(1)

            valor = valor.replace(",", ".")

            return float(valor)

        return None

    # ============================================
    # MATERIAL
    # ============================================

    def detectar_material(self, texto):

        for chave, valor in self.materiais.items():

            if chave in texto:

                return valor

        return None

    # ============================================
    # TIPO
    # ============================================

    def detectar_tipo(self, texto):

        for chave, valor in self.tipos.items():

            if chave in texto:

                return valor

        return None

    # ============================================
    # NATUREZA
    # ============================================

    def determinar_natureza(self, tipologia):

        mapa = {

            "IE-SUB": "infraestrutura_eletrica",

            "IE-ILU": "iluminacao",

            "IE-BOM": "equipamento_mecanico",

            "IE-CAL": "equipamento_termico",

            "IE-CCM": "controle_eletrico",

            "IE-COM": "utilities",

            "ED-ADM": "edificacao_administrativa",

            "ED-IND": "edificacao_industrial",

            "ED-FRI": "edificacao_refrigerada",

            "EST-COB": "cobertura",

            "PV-CON": "pavimentacao",

            "FC-MUR": "fechamento",

            "IH-PRK": "pipe_rack",

            "OC-DIQ": "obras_civis"
        }

        return mapa.get(
            tipologia,
            "indefinido"
        )

    # ============================================
    # ÁREA
    # ============================================

    def detectar_granularidade(self, unidade):

        if unidade is None:
            return "desconhecida"

        unidade = unidade.lower()

        if "m²" in unidade:
            return "area"

        if "m3" in unidade:
            return "volume"

        if "m³" in unidade:
            return "volume"

        if "unid" in unidade:
            return "equipamento"

        if unidade == "m":
            return "linear"

        return "desconhecida"

    # ============================================
    # ANALISE PRINCIPAL
    # ============================================

    def analisar(
        self,
        descricao,
        tipologia=None,
        area=None,
        unidade=None
    ):

        texto = self.normalizar(
            descricao
        )

        resultado = {

            "descricao_original": descricao,

            "tipo":
                self.detectar_tipo(
                    texto
                ),

            "material":
                self.detectar_material(
                    texto
                ),

            "altura":
                self.extrair_altura(
                    texto
                ),

            "comprimento":
                self.extrair_comprimento(
                    texto
                ),

            "tipologia":
                tipologia,

            "natureza":
                self.determinar_natureza(
                    tipologia
                ),

            "area":
                area,

            "unidade":
                unidade,

            "granularidade":
                self.detectar_granularidade(
                    unidade
                )
        }

        return resultado


if __name__ == "__main__":

    exemplo = (
        "POSTES DE CONCRETO "
        "CIRCULAR DE 12 M DE ALTURA"
    )

    interpretador = CostInterpreter()

    resultado = interpretador.analisar(

        descricao=exemplo,

        tipologia="IE-ILU",

        area=6,

        unidade="unid"
    )

    print()

    for chave, valor in resultado.items():

        print(
            f"{chave}: {valor}"
        )