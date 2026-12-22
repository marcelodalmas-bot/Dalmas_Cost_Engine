"""Parser geográfico ICOCED (DANE), Anexo 1.

Lê o XLSX oficial já baixado e seleciona domínio, ano e mês.
Os dados são índices (base dez/2021=100), não preços monetários.
"""

import argparse
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_XLSX = ROOT / "data" / "raw" / "co_icoced_oct2026.xlsx"
# Mapeamento explícito do domínio Cali AU, conforme rodapé do Anexo 1.
# Esse índice representa o domínio agregado, não valores municipais individuais.
MUNICIPIO_A_DOMINIO = {
    "cali": "Cali AU",
    "palmira": "Cali AU",
    "jamundi": "Cali AU",
    "yumbo": "Cali AU",
}

MONTHS = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5,
    "junio": 6, "julio": 7, "agosto": 8, "septiembre": 9,
    "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
}


def _normalize(value):
    text = unicodedata.normalize("NFKD", str(value or ""))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text.casefold().replace("_", " ").replace("*", "")).strip()


def _domains(sheet):
    """Descobre os grupos de quatro colunas na linha de domínios (índice 7)."""
    if sheet.shape[0] < 12:
        raise ValueError("Anexo 1 incompleto: cabeçalhos não encontrados")
    domains = {}
    for col in range(6, sheet.shape[1] - 3):
        value = sheet.iat[7, col]
        if pd.isna(value):
            continue
        title = str(value).strip()
        if not title:
            continue
        # A primeira coluna do grupo é o índice; as seguintes são as variações.
        if _normalize(sheet.iat[9, col]) != "numero indice":
            continue
        if _normalize(sheet.iat[10, col + 1]) != "mensual":
            continue
        domains[title] = col
    if not domains:
        raise ValueError("Nenhum domínio geográfico encontrado no Anexo 1")
    return domains


def listar_dominios(arquivo=DEFAULT_XLSX):
    sheet = pd.read_excel(arquivo, sheet_name="Anexo 1", header=None, engine="openpyxl")
    return list(_domains(sheet))


def consultar_icoced(cidade="Cali", ano=2026, mes=10, arquivo=DEFAULT_XLSX):
    """Retorna registro do domínio solicitado; falha de forma explícita se ausente.

    'Cali' seleciona 'Cali AU*' (área urbana ampliada, não só município).
    Aceita nomes completos de domínios e nomes curtos sem sufixo AU/AM/AR.
    """
    ano = int(ano)
    mes = int(mes)
    if not 1 <= mes <= 12:
        raise ValueError("Mês deve ficar entre 1 e 12")
    arquivo = Path(arquivo)
    if not arquivo.is_file():
        raise FileNotFoundError(f"Planilha ICOCED não encontrada: {arquivo}")
    sheet = pd.read_excel(arquivo, sheet_name="Anexo 1", header=None, engine="openpyxl")
    domains = _domains(sheet)
    wanted = _normalize(cidade)
    domain_requested = MUNICIPIO_A_DOMINIO.get(wanted, cidade)
    wanted_domain = _normalize(domain_requested)
    matches = []
    for title, col in domains.items():
        normalized = _normalize(title)
        short = re.sub(r"\s+(au|am|ar)$", "", normalized).strip()
        if wanted_domain in (normalized, short):
            matches.append((title, col))
    if len(matches) != 1:
        raise ValueError(
            f"Domínio '{cidade}' não identificado de maneira única. "
            f"Disponíveis: {', '.join(domains)}"
        )
    domain, col = matches[0]

    # O ano aparece somente na primeira linha de cada bloco anual.
    data = sheet.iloc[11:].copy()
    years = pd.to_numeric(data.iloc[:, 0], errors="coerce").ffill()
    month_numbers = data.iloc[:, 1].map(lambda v: MONTHS.get(_normalize(v)))
    selection = data.loc[(years == ano) & (month_numbers == mes)]
    if len(selection) != 1:
        raise LookupError(
            f"Referência {ano}-{mes:02d} não encontrada ou duplicada em Anexo 1"
        )
    row = selection.iloc[0]
    fields = ("indice_geral", "variacao_mensal", "variacao_ano", "variacao_anual")
    values = {}
    for offset, field in enumerate(fields):
        numeric = pd.to_numeric(row.iloc[col + offset], errors="coerce")
        if pd.isna(numeric):
            raise ValueError(f"Valor ausente/inválido para {field} em {domain} {ano}-{mes:02d}")
        values[field] = float(numeric)

    result = {
        "pais": "CO",
        "fonte": "DANE",
        "indice": "ICOCED",
        "ano": ano,
        "mes": mes,
        **values,
        "data_referencia": f"{ano}-{mes:02d}",
        "data_coleta": datetime.now(timezone.utc).isoformat(),
        "metadados": {
            "dominio_geografico": domain.rstrip("* "),
            "cidade_consultada": cidade,
            "municipio_consultado": cidade if wanted in MUNICIPIO_A_DOMINIO else None,
            "mapeamento_municipal": wanted in MUNICIPIO_A_DOMINIO,
            "municipios_abrangidos": ["Cali", "Jamundí", "Palmira", "Yumbo"] if _normalize(domain) == "cali au" else None,
            "abrangencia": "domínio geográfico (não necessariamente município isolado)",
            "base_indice": "dezembro de 2021 = 100",
            "arquivo_origem": arquivo.name,
            "planilha": "Anexo 1",
        },
    }
    return result


def main():
    parser = argparse.ArgumentParser(description="Consulta geográfica ICOCED Anexo 1")
    parser.add_argument("--cidade", default="Cali")
    parser.add_argument("--ano", type=int, default=2026)
    parser.add_argument("--mes", type=int, default=10)
    parser.add_argument("--arquivo", type=Path, default=DEFAULT_XLSX)
    parser.add_argument("--saida", type=Path)
    parser.add_argument("--listar-dominios", action="store_true")
    args = parser.parse_args()
    if args.listar_dominios:
        print("\n".join(listar_dominios(args.arquivo)))
        return
    result = consultar_icoced(args.cidade, args.ano, args.mes, args.arquivo)
    output = json.dumps(result, ensure_ascii=False, indent=2)
    if args.saida:
        args.saida.parent.mkdir(parents=True, exist_ok=True)
        args.saida.write_text(output + "\n", encoding="utf-8")
        print(f"JSON salvo: {args.saida}")
    print(output)


if __name__ == "__main__":
    main()
