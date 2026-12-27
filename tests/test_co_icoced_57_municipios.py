import json
import unicodedata
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]

def normalize(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s.casefold().strip()) if not unicodedata.combining(c))

def load(name):
    return json.loads((ROOT / 'config' / name).read_text(encoding='utf-8-sig'))

@pytest.fixture(scope='module')
def data():
    return load('co_icoced_geography.json')

def test_19_dominios_57_municipios(data):
    assert len(data['dominios']) == 19
    assert sum(len(d['municipios_confirmados']) for d in data['dominios']) == 57

def test_municipios_unicos(data):
    keys = [normalize(m) for d in data['dominios'] for m in d['municipios_confirmados']]
    assert len(keys) == len(set(keys)) == 57

def test_todos_os_municipios_consultaveis(data):
    for domain in data['dominios']:
        for municipality in domain['municipios_confirmados']:
            assert data['aliases_consulta'][normalize(municipality)] == domain['nome']

def test_aliases_apontam_para_dominios_validos(data):
    valid = {d['nome'] for d in data['dominios']}
    assert set(data['aliases_consulta'].values()) <= valid
    assert data['aliases_consulta']['medelin'] == 'Valle del Aburra'

def test_auditoria_alinhada_ao_catalogo(data):
    audit = load('co_icoced_municipal_audit.json')
    expected = {normalize(m): d['nome'] for d in data['dominios'] for m in d['municipios_confirmados']}
    assert len(audit['registros']) == 57
    assert {normalize(r['municipio']): r['dominio_proposto'] for r in audit['registros']} == expected
    assert all(r['status'] == 'confirmado_no_projeto' and r['habilitado_no_parser'] for r in audit['registros'])
    assert all(r['fonte_icoced_municipal'] for r in audit['registros'])

@pytest.mark.parametrize('municipio,dominio', [('Bello','Valle del Aburra'),('Soacha','Bogotá_Cundinamarca AR'),('Turbaco','Cartagena AU'),('Dosquebradas','Centro Occidente AM'),('Yumbo','Cali AU')])
def test_exemplos_novos_e_antigos(data,municipio,dominio):
    assert data['aliases_consulta'][normalize(municipio)] == dominio
