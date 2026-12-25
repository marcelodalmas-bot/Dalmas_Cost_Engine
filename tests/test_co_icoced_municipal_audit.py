"""Validação conservadora da auditoria municipal ICOCED (sem rede)."""
import json
import unicodedata
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'config' / 'co_icoced_municipal_audit.json'
CATALOG = ROOT / 'config' / 'co_icoced_geography.json'
STATUSES = {'confirmado_no_projeto', 'pendente', 'rejeitado'}


def norm(value):
    value = unicodedata.normalize('NFKD', value.strip().casefold())
    return ''.join(c for c in value if not unicodedata.combining(c))


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def validate(data):
    assert isinstance(data, dict)
    assert data['esquema'] == 'co_icoced_municipal_audit_v1'
    assert data['pais'] == 'CO' and data['indice'] == 'ICOCED'
    assert data['total_municipios_informado_pelo_dane'] == 57
    assert data['total_dominios_informado_pelo_dane'] == 19
    records = data['registros']
    assert isinstance(records, list) and records
    names = set()
    for row in records:
        assert isinstance(row, dict)
        name = row['municipio']
        assert isinstance(name, str) and name.strip()
        key = norm(name)
        assert key not in names, f'Município duplicado: {name}'
        names.add(key)
        assert row['status'] in STATUSES
        assert isinstance(row['habilitado_no_parser'], bool)
        if row['status'] != 'confirmado_no_projeto':
            assert row['habilitado_no_parser'] is False
        assert row['codigo_divipola'] is None or (
            isinstance(row['codigo_divipola'], str)
            and len(row['codigo_divipola']) == 5
            and row['codigo_divipola'].isdigit()
        )
        assert row['fonte_icoced_municipal'] is None or isinstance(row['fonte_icoced_municipal'], str)
    return records


def test_arquivo_auditoria_existe_e_e_json_valido():
    assert AUDIT.is_file()
    assert isinstance(read_json(AUDIT), dict)


def test_esquema_e_regras_do_catalogo_de_auditoria():
    validate(read_json(AUDIT))


def test_seis_mapeamentos_preexistentes_preservados():
    records = {norm(r['municipio']): r for r in validate(read_json(AUDIT))}
    expected = {'Cali': 'Cali AU', 'Palmira': 'Cali AU', 'Jamundí': 'Cali AU',
                'Yumbo': 'Cali AU', 'Bogotá': 'Bogotá_Cundinamarca AR',
                'Medellín': 'Valle del Aburra'}
    for municipality, domain in expected.items():
        row = records[norm(municipality)]
        assert row['dominio_proposto'] == domain
        assert row['status'] == 'confirmado_no_projeto'
        assert row['habilitado_no_parser'] is True


def test_bello_pendente_e_bloqueado():
    records = {norm(r['municipio']): r for r in validate(read_json(AUDIT))}
    assert records['bello']['status'] == 'pendente'
    assert records['bello']['habilitado_no_parser'] is False


def test_auditoria_nao_se_declara_lista_completa():
    data = read_json(AUDIT)
    assert len(data['registros']) < data['total_municipios_informado_pelo_dane']
    assert 'parcial' in data['nota'].casefold()


def test_dominios_propostos_existem_no_catalogo():
    catalog = read_json(CATALOG)
    domains = catalog['dominios']
    if isinstance(domains, dict):
        valid = set(domains)
    else:
        valid = {d if isinstance(d, str) else d.get('nome', d.get('dominio_geografico')) for d in domains}
    assert len(valid) == 19
    for row in validate(read_json(AUDIT)):
        if row['dominio_proposto'] is not None:
            assert row['dominio_proposto'] in valid, row['municipio']


def test_pendente_nao_entra_nos_aliases_operacionais():
    catalog = read_json(CATALOG)
    aliases = catalog['aliases_consulta']
    assert isinstance(aliases, dict)
    pending = {norm(r['municipio']) for r in validate(read_json(AUDIT))
               if r['status'] != 'confirmado_no_projeto'}
    assert not pending.intersection(map(norm, aliases)), 'Município pendente habilitado no catálogo operacional'


@pytest.mark.parametrize('mutation', ['duplicado', 'pendente_ativo', 'status_invalido', 'codigo_invalido'])
def test_rejeita_mutacoes_invalidas(mutation):
    data = read_json(AUDIT)
    if mutation == 'duplicado':
        data['registros'].append(dict(data['registros'][0], municipio=data['registros'][0]['municipio'].upper()))
    elif mutation == 'pendente_ativo':
        data['registros'][-1]['habilitado_no_parser'] = True
    elif mutation == 'status_invalido':
        data['registros'][-1]['status'] = 'aprovado_sem_evidencia'
    else:
        data['registros'][-1]['codigo_divipola'] = 123
    with pytest.raises(AssertionError):
        validate(data)
