"""Consulta geográfica ICOCED usando config/co_icoced_geography.json."""
import argparse
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_XLSX = ROOT / "data" / "raw" / "co_icoced_oct2026.xlsx"
CATALOG_FILE = ROOT / "config" / "co_icoced_geography.json"
MONTHS = dict(zip(("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre").split(), range(1, 13)))
MONTHS["setiembre"] = 9


def _normalize(value):
    text = unicodedata.normalize("NFKD", str(value or ""))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text.casefold().replace("_", " ").replace("*", "")).strip()


def carregar_catalogo(arquivo=CATALOG_FILE):
    caminho = Path(arquivo)
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    dominios = dados.get("dominios")
    aliases = dados.get("aliases_consulta")
    if not isinstance(dominios, list) or not isinstance(aliases, dict):
        raise ValueError("Catálogo ICOCED inválido: dominios/aliases_consulta")
    nomes = [d["nome"] for d in dominios]
    if len(nomes) != len(set(map(_normalize, nomes))):
        raise ValueError("Catálogo ICOCED possui domínios duplicados")
    nomes_normalizados = {_normalize(nome) for nome in nomes}
    mapa = {}
    for alias, dominio in aliases.items():
        if _normalize(dominio) not in nomes_normalizados:
            raise ValueError(f"Alias {alias} aponta para domínio não cadastrado: {dominio}")
        chave = _normalize(alias)
        if chave in mapa and mapa[chave] != dominio:
            raise ValueError(f"Alias ambíguo: {alias}")
        mapa[chave] = dominio
    return dados, mapa


def _domains(sheet):
    if sheet.shape[0] < 12:
        raise ValueError("Anexo 1 incompleto")
    domains = {}
    for col in range(6, sheet.shape[1] - 3):
        title = sheet.iat[7, col]
        if pd.isna(title):
            continue
        if _normalize(sheet.iat[9, col]) != "numero indice":
            continue
        if _normalize(sheet.iat[10, col + 1]) != "mensual":
            continue
        domains[str(title).strip()] = col
    if not domains:
        raise ValueError("Nenhum domínio geográfico encontrado no Anexo 1")
    return domains


def listar_dominios(arquivo=DEFAULT_XLSX):
    sheet = pd.read_excel(arquivo, sheet_name="Anexo 1", header=None, engine="openpyxl")
    return list(_domains(sheet))


def consultar_icoced(cidade="Cali", ano=2026, mes=10, arquivo=DEFAULT_XLSX):
    ano, mes = int(ano), int(mes)
    if not 1 <= mes <= 12:
        raise ValueError("Mês deve ficar entre 1 e 12")
    arquivo = Path(arquivo)
    if not arquivo.is_file():
        raise FileNotFoundError(f"Planilha ICOCED não encontrada: {arquivo}")
    catalogo, aliases = carregar_catalogo()
    sheet = pd.read_excel(arquivo, sheet_name="Anexo 1", header=None, engine="openpyxl")
    domains = _domains(sheet)
    solicitado = _normalize(cidade)
    dominio_alvo = _normalize(aliases.get(solicitado, cidade))
    matches = []
    for title, col in domains.items():
        normalized = _normalize(title)
        short = re.sub(r"\s+(au|am|ar)$", "", normalized).strip()
        if dominio_alvo in (normalized, short):
            matches.append((title, col))
    if len(matches) != 1:
        raise ValueError(f"Domínio '{cidade}' não identificado de maneira única. Disponíveis: {', '.join(domains)}")
    domain, col = matches[0]
    data = sheet.iloc[11:].copy()
    years = pd.to_numeric(data.iloc[:, 0], errors="coerce").ffill()
    months = data.iloc[:, 1].map(lambda v: MONTHS.get(_normalize(v)))
    rows = data.loc[(years == ano) & (months == mes)]
    if len(rows) != 1:
        raise LookupError(f"Referência {ano}-{mes:02d} não encontrada ou duplicada em Anexo 1")
    row = rows.iloc[0]
    values = {}
    for offset, field in enumerate(("indice_geral", "variacao_mensal", "variacao_ano", "variacao_anual")):
        number = pd.to_numeric(row.iloc[col + offset], errors="coerce")
        if pd.isna(number):
            raise ValueError(f"Valor inválido para {field} em {domain}")
        values[field] = float(number)
    canonical = _normalize(domain)
    entry = next((d for d in catalogo["dominios"] if _normalize(d["nome"]) == canonical), None)
    if entry is None:
        raise ValueError(f"Domínio do anexo não consta no catálogo: {domain}")
    return {
        "pais": "CO", "fonte": "DANE", "indice": "ICOCED", "ano": ano, "mes": mes,
        **values, "data_referencia": f"{ano}-{mes:02d}",
        "data_coleta": datetime.now(timezone.utc).isoformat(),
        "metadados": {
            "dominio_geografico": domain.rstrip("* "),
            "cidade_consultada": cidade,
            "municipio_consultado": cidade if solicitado in aliases else None,
            "mapeamento_municipal": solicitado in aliases,
            "municipios_abrangidos": (
                entry["municipios_confirmados"] if entry.get("composicao_municipal_completa_verificada") else None
            ),
            "abrangencia": "domínio geográfico (não necessariamente município isolado)",
            "base_indice": "dezembro de 2021 = 100",
            "arquivo_origem": arquivo.name, "planilha": "Anexo 1",
            "catalogo_geografico": CATALOG_FILE.name,
        },
    }


def main():
    ap = argparse.ArgumentParser(description="Consulta geográfica ICOCED")
    ap.add_argument("--cidade", default="Cali")
    ap.add_argument("--ano", type=int, default=2026)
    ap.add_argument("--mes", type=int, default=10)
    ap.add_argument("--arquivo", type=Path, default=DEFAULT_XLSX)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--listar-dominios", action="store_true")
    args = ap.parse_args()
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
