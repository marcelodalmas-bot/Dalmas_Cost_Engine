from pathlib import Path

ARQUIVO = Path("base_testes.py")

print("=" * 70)
print("DIAGNÓSTICO DE ABAS METRICAS")
print("=" * 70)

if not ARQUIVO.exists():
    print("❌ Arquivo base_testes.py não encontrado")
    raise SystemExit(1)

texto = ARQUIVO.read_text(
    encoding="utf-8",
    errors="ignore"
)

linhas = texto.splitlines()

ocorrencias = []

for numero, linha in enumerate(linhas, start=1):

    if 'create_sheet("METRICAS")' in linha:
        ocorrencias.append((numero, linha.strip()))

print()

if not ocorrencias:
    print("✅ Nenhuma criação de METRICAS encontrada")

elif len(ocorrencias) == 1:
    print("✅ Apenas uma aba METRICAS encontrada")
    print()
    print(f"Linha {ocorrencias[0][0]}:")
    print(ocorrencias[0][1])

else:

    print(
        f"❌ Foram encontradas "
        f"{len(ocorrencias)} criações da aba METRICAS"
    )

    print()

    for linha_num, conteudo in ocorrencias:

        print(
            f"Linha {linha_num}: "
            f"{conteudo}"
        )

        inicio = max(0, linha_num - 3)
        fim = min(len(linhas), linha_num + 10)

        print("-" * 50)

        for i in range(inicio, fim):
            print(
                f"{i+1:04d}: {linhas[i]}"
            )

        print("-" * 50)

print()
print("=" * 70)