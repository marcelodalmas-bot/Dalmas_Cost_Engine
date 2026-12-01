from pathlib import Path

SCRIPT = Path("base_testes.py")

if not SCRIPT.exists():
    print("❌ base_testes.py não encontrado")
    raise SystemExit(1)

codigo = SCRIPT.read_text(
    encoding="utf-8",
    errors="ignore"
)

itens = {
    "Aba BASE_TESTES": "BASE_TESTES",
    "Aba DASHBOARD": "DASHBOARD",
    "Aba METRICAS": "METRICAS",
    "GoLive": 'GoLive',
    "Cobertura": 'Cobertura',
    "Taxa Aprovação": 'Taxa Aprovação',
    "Taxa Reprovação": 'Taxa Reprovação',
    "Gráfico Pizza": 'PieChart',
    "Gráfico Barras": 'BarChart',
    "Tabela Excel": 'tbl_Testes',
    "Pontuação": 'Pontuação',
    "Defeitos": 'Defeitos',
    "Go / No-Go": 'NO-GO',
    "Validação Status": 'DataValidation',
    "Formatação Condicional": 'FormulaRule',
}

print()
print("=" * 70)
print("AUDITORIA V6.1.0")
print("=" * 70)

ok = 0

for nome, chave in itens.items():

    if chave in codigo:
        print(f"✅ {nome}")
        ok += 1
    else:
        print(f"❌ {nome}")

total = len(itens)

percentual = round(
    (ok / total) * 100,
    1
)

print()
print("=" * 70)
print(f"IMPLEMENTAÇÃO: {percentual}%")
print("=" * 70)

if percentual >= 95:
    print("✅ VERSÃO PRONTA PARA EMPACOTAMENTO")
elif percentual >= 80:
    print("⚠️ VERSÃO QUASE PRONTA")
else:
    print("❌ IMPLEMENTAÇÃO INCOMPLETA")

print("=" * 70)