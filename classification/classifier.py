from rules import RULES


def classify(text):

    text = text.upper()

    for key, value in RULES.items():

        if key in text:
            return value

    return "REVISAO_MANUAL"


print(classify("SUBESTACION ELECTRICA"))

print(classify("PIPE RACK INDUSTRIAL"))

print(classify("PLANTA DE TRATAMIENTO DE AGUAS RESIDUALES"))

print(classify("FABRICA DE MARGARINAS"))

print(classify("CAMARA FRIA / CAVA"))