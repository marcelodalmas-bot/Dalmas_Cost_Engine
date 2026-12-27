"""Testes de integridade DIVIPOLA, independentes da rede e do relatorio local."""
import json
import re
import unicodedata
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8-sig'))

def key(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s.casefold().strip()) if not unicodedata.combining(c))

def validate(audit, catalog):
    rows = audit['registros']
    assert len(rows) == 57 and len(catalog['dominios']) == 19
    expected = {key(m): d['nome'] for d in catalog['dominios'] for m in d['municipios_confirmados']}
    assert len(expected) == 57
    names, codes = set(), set()
    for row in rows:
        name = key(row['municipio'])
        code = row['codigo_divipola']
        assert name in expected and name not in names
        assert row['dominio_proposto'] == expected[name]
        assert isinstance(code, str) and re.fullmatch(r'\d{5}', code)
        assert code not in codes
        assert row['fonte_divipola'] and row['nome_divipola'] and row['departamento_divipola']
        names.add(name)
        codes.add(code)
    assert names == set(expected)
    assert audit['validacao_divipola']['total'] == 57

@pytest.fixture
def data():
    return read('config/co_icoced_municipal_audit.json'), read('config/co_icoced_geography.json')

def test_57_codigos_unicos_e_dominios(data):
    validate(*data)

def test_codigos_cali_cartagena(data):
    audit, _ = data
    by_name = {key(r['municipio']):r['codigo_divipola'] for r in audit['registros']}
    assert by_name['cali'] == '76001'
    assert by_name['cartagena'] == '13001'

@pytest.mark.parametrize('invalid', ['duplicado', 'sem_codigo', 'codigo_numerico', 'dominio_errado', 'sem_fonte'])
def test_rejeita_auditoria_invalida(data, invalid):
    audit, catalog = data
    row = audit['registros'][0]
    if invalid == 'duplicado':
        audit['registros'][1]['codigo_divipola'] = row['codigo_divipola']
    elif invalid == 'sem_codigo':
        row['codigo_divipola'] = None
    elif invalid == 'codigo_numerico':
        row['codigo_divipola'] = 5001
    elif invalid == 'dominio_errado':
        row['dominio_proposto'] = 'INVALIDO'
    else:
        row['fonte_divipola'] = None
    with pytest.raises(AssertionError):
        validate(audit, catalog)
