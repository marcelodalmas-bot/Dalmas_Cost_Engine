"""Substitui testes da auditoria antiga, que exigiam Bello pendente."""
import json
import unicodedata
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'config/co_icoced_municipal_audit.json'
CATALOG = ROOT / 'config/co_icoced_geography.json'

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s.casefold().strip()) if not unicodedata.combining(c))

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def validate(data):
    assert data['esquema'] == 'co_icoced_municipal_audit_v1'
    assert data['pais'] == 'CO' and data['indice'] == 'ICOCED'
    assert data['total_municipios_informado_pelo_dane'] == 57
    assert data['total_dominios_informado_pelo_dane'] == 19
    records = data['registros']
    assert len(records) == 57
    names = set()
    for r in records:
        key = norm(r['municipio'])
        assert key and key not in names
        names.add(key)
        assert r['status'] in {'confirmado_no_projeto', 'pendente', 'rejeitado'}
        assert isinstance(r['habilitado_no_parser'], bool)
        if r['status'] != 'confirmado_no_projeto':
            assert not r['habilitado_no_parser']
        if r['habilitado_no_parser']:
            assert r['fonte_icoced_municipal']
        code = r['codigo_divipola']
        assert code is None or (isinstance(code, str) and len(code) == 5 and code.isdigit())
    return records

def test_json_valido():
    assert isinstance(read(AUDIT), dict)

def test_esquema_valido():
    validate(read(AUDIT))

def test_bello_documentado():
    row = next(r for r in validate(read(AUDIT)) if norm(r['municipio']) == 'bello')
    assert row['status'] == 'confirmado_no_projeto' and row['habilitado_no_parser']

def test_57_associacoes_coerentes():
    catalog = read(CATALOG)
    expected = {norm(m): d['nome'] for d in catalog['dominios'] for m in d['municipios_confirmados']}
    records = validate(read(AUDIT))
    assert {norm(r['municipio']): r['dominio_proposto'] for r in records} == expected

def test_aliases_coerentes():
    aliases = read(CATALOG)['aliases_consulta']
    for r in validate(read(AUDIT)):
        assert aliases[norm(r['municipio'])] == r['dominio_proposto']

@pytest.mark.parametrize('mutation', ['duplicado','pendente_ativo','status_invalido','codigo_invalido','sem_fonte'])
def test_rejeita_mutacoes_invalidas(mutation):
    data = read(AUDIT)
    row = data['registros'][0]
    if mutation == 'duplicado':
        data['registros'][1]['municipio'] = row['municipio'].upper()
    elif mutation == 'pendente_ativo':
        row['status'] = 'pendente'
    elif mutation == 'status_invalido':
        row['status'] = 'desconhecido'
    elif mutation == 'codigo_invalido':
        row['codigo_divipola'] = 123
    else:
        row['fonte_icoced_municipal'] = None
    with pytest.raises(AssertionError):
        validate(data)
