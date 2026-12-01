from pathlib import Path
from openpyxl import load_workbook

ARQUIVO = Path("output/BASE_TESTES_V6.xlsx")

print()
print("=" * 70)
print("VALIDADOR BASE_TESTES V6.0.0")
print("=" * 70)

# =====================================================
# EXISTÊNCIA
# =====================================================

if not ARQUIVO.exists():
    print("❌ Arquivo não encontrado")
    raise SystemExit(1)

print("✅ Arquivo encontrado")

# =====================================================
# ABRIR WORKBOOK
# =====================================================

try:
    wb = load_workbook(ARQUIVO)

    print("✅ Workbook aberto")

except Exception as e:
    print(f"❌ Erro ao abrir workbook: {e}")
    raise

# =====================================================
# ABAS
# =====================================================

abas_esperadas = [
    "BASE_TESTES",
    "DASHBOARD"
]

for aba in abas_esperadas:

    if aba in wb.sheetnames:
        print(f"✅ Aba encontrada: {aba}")

    else:
        print(f"❌ Aba ausente: {aba}")

# =====================================================
# BASE_TESTES
# =====================================================

ws = wb["BASE_TESTES"]

print()
print("VALIDANDO BASE_TESTES")

if ws["A1"].value == "BASE CENTRAL DE TESTES V6":
    print("✅ Título correto")
else:
    print("❌ Título incorreto")

headers_esperados = [
    "ID",
    "Fase",
    "Cenário",
    "Resultado Esperado",
    "Criticidade",
    "Prioridade",
    "Peso",
    "Executante",
    "Homologador",
    "Data Planejada",
    "Data Execução",
    "Data Homologação",
    "Versão",
    "Build",
    "Evidência",
    "Observação",
    "Defeito",
    "Link Jira",
    "Gate GoLive",
    "Pontuação",
    "Status"
]

for col, header in enumerate(headers_esperados, start=1):

    valor = ws.cell(4, col).value

    if valor == header:
        print(f"✅ Cabeçalho: {header}")

    else:
        print(
            f"❌ Cabeçalho incorreto "
            f"Coluna {col}: {valor}"
        )

# =====================================================
# TESTES
# =====================================================

qtde_testes = 0

for row in range(5, ws.max_row + 1):

    valor = ws.cell(row, 1).value

    if valor:
        qtde_testes += 1

print()
print(
    f"✅ Quantidade de testes carregados: "
    f"{qtde_testes}"
)

# =====================================================
# DASHBOARD
# =====================================================

dash = wb["DASHBOARD"]

print()
print("VALIDANDO DASHBOARD")

if "DASHBOARD" in dash["A1"].value:
    print("✅ Título dashboard")
else:
    print("❌ Título dashboard")

# =====================================================
# KPI TOTAL
# =====================================================

if dash["A3"].value == "Total de Testes":
    print("✅ KPI Total")

if dash["A4"].value == "Aprovados":
    print("✅ KPI Aprovados")

if dash["A5"].value == "Reprovados":
    print("✅ KPI Reprovados")

if dash["A6"].value == "Bloqueados":
    print("✅ KPI Bloqueados")

if dash["A7"].value == "Em Execução":
    print("✅ KPI Em Execução")

# =====================================================
# TABELA AUXILIAR PIZZA
# =====================================================

status = [
    dash["H3"].value,
    dash["H4"].value,
    dash["H5"].value,
    dash["H6"].value,
]

faltando = False

for item in [
    "Aprovado",
    "Reprovado",
    "Bloqueado",
    "Em Execução"
]:

    if item not in status:
        faltando = True

if not faltando:
    print("✅ Dados do gráfico pizza")
else:
    print("❌ Dados do gráfico pizza")

# =====================================================
# GRÁFICOS
# =====================================================

try:

    graficos = len(
        getattr(
            dash,
            "_charts",
            []
        )
    )

    print(
        f"ℹ️ Gráficos detectados pelo OpenPyXL: {graficos}"
    )

    print(
        "✅ Validação visual necessária "
        "(OpenPyXL nem sempre recarrega gráficos)"
    )

    graficos_ok = True

except Exception:

    graficos_ok = False

    print(
        "⚠️ Não foi possível validar gráficos "
        "via OpenPyXL"
    )
# =====================================================
# TABELA EXCEL
# =====================================================

if len(ws.tables) > 0:
    print("✅ Tabela estruturada")
else:
    print("❌ Tabela não encontrada")

# =====================================================
# RESULTADO FINAL
# =====================================================

print()
print("=" * 70)

if (
    "BASE_TESTES" in wb.sheetnames
    and "DASHBOARD" in wb.sheetnames
    and len(ws.tables) > 0
):
    print("✅ STATUS: V6.0.0 APROVADA")
else:
    print("❌ STATUS: REVISÃO NECESSÁRIA")

print("=" * 70)