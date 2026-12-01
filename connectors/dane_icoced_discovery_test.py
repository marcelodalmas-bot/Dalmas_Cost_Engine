import requests
import re

URL = (
    "https://www.dane.gov.co/index.php/"
    "estadisticas-por-tema/"
    "precios-y-costos/"
    "indice-de-costos-de-la-construccion-de-edificaciones-icoced"
)

html = requests.get(URL, timeout=60).text

matches = re.findall(
    r'anex-ICOCED-[^"]+\.xlsx',
    html,
    flags=re.IGNORECASE
)

print("Total encontrados:", len(matches))

for item in matches[:20]:
    print(item)