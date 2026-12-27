"""Integra DIVIPOLA validado na auditoria ICOCED, com validacao e backup.
Execute na raiz do Dalmas_Cost_Engine: python integrate_co_icoced_divipola.py
Nao modifica o parser nem o catalogo geografico operacional.
"""
import json
import os
import re
import shutil
import tempfile
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / 'co_icoced_divipola_validation.json'
AUDIT = ROOT / 'config/co_icoced_municipal_audit.json'
CATALOG = ROOT / 'config/co_icoced_geography.json'
BACKUP = ROOT / 'config/co_icoced_municipal_audit.before_divipola.json'

def key(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s.casefold().strip()) if not unicodedata.combining(c))

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def build(report, audit, catalog):
    if report.get('total') != 57 or report.get('validados') != 57 or report.get('revisao_manual') != 0:
        raise ValueError('Relatorio DIVIPOLA nao esta 57/57 validado')
    rows = report.get('municipios', [])
    if len(rows) != 57 or len(audit.get('registros', [])) != 57:
        raise ValueError('Auditoria ou relatorio nao contem 57 municipios')
    expected = {key(m): d['nome'] for d in catalog['dominios'] for m in d['municipios_confirmados']}
    if len(expected) != 57 or len(catalog['dominios']) != 19:
        raise ValueError('Catalogo operacional nao contem 57 municipios e 19 dominios')
    by_name = {}
    codes = set()
    for row in rows:
        name = key(row['municipio'])
        matches = row.get('correspondencias', [])
        if row.get('status') != 'validado' or len(matches) != 1 or name in by_name:
            raise ValueError('Correspondencia ambigua ou repetida: ' + row['municipio'])
        match = matches[0]
        code = match['codigo_divipola']
        if not isinstance(code, str) or not re.fullmatch(r'\d{5}', code) or code in codes:
            raise ValueError('Codigo DIVIPOLA invalido ou duplicado: ' + str(code))
        if expected.get(name) != row['dominio_icoced']:
            raise ValueError('Dominio ICOCED divergente: ' + row['municipio'])
        codes.add(code)
        by_name[name] = (code, match)
    if set(by_name) != set(expected):
        raise ValueError('Municipios divergentes entre relatorio e catalogo')
    seen = set()
    for row in audit['registros']:
        name = key(row['municipio'])
        if name in seen or name not in by_name or row['dominio_proposto'] != expected[name]:
            raise ValueError('Auditoria divergente: ' + row['municipio'])
        seen.add(name)
        code, match = by_name[name]
        row['codigo_divipola'] = code
        row['nome_divipola'] = match['nome_divipola']
        row['departamento_divipola'] = match['departamento']
        row['fonte_divipola'] = report['fonte_divipola']
    audit['validacao_divipola'] = {'status':'57_de_57_validados', 'fonte':report['fonte_divipola'], 'total':57}
    return audit

def main():
    updated = build(read(REPORT), read(AUDIT), read(CATALOG))
    BACKUP.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(AUDIT, BACKUP)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=AUDIT.parent, suffix='.tmp', delete=False) as f:
            tmp = Path(f.name)
            json.dump(updated, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(tmp, AUDIT)
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()
    print('57 codigos DIVIPOLA integrados em:', AUDIT)
    print('Backup anterior:', BACKUP)

if __name__ == '__main__':
    main()
