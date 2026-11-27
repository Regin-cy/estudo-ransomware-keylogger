
from pathlib import Path

# Pasta exclusiva para os arquivos de teste
PASTA_TESTE = Path("arquivos_teste")
PASTA_TESTE.mkdir(exist_ok=True)

# Criando arquivos fictícios
(PASTA_TESTE / "arquivo1.txt").write_text(
    "Este e um arquivo de teste.", encoding="utf-8"
)

(PASTA_TESTE / "arquivo2.txt").write_text(
    "Este e outro arquivo de teste.", encoding="utf-8"
)

print("Simulacao iniciada!")
print("Arquivos de teste criados com sucesso.")

for arquivo in PASTA_TESTE.iterdir():
    print(f"- {arquivo.name}")

print("\nNenhum arquivo real foi alterado.")

