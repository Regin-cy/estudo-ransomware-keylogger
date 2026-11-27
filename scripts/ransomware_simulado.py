
from pathlib import Path
import shutil

# Pastas da simulacao
PASTA_TESTE = Path("arquivos_teste")
PASTA_BACKUP = Path("backups")

PASTA_TESTE.mkdir(exist_ok=True)
PASTA_BACKUP.mkdir(exist_ok=True)

# Criando arquivos ficticios
arquivos = {
    "arquivo1.txt": "Este e um arquivo de teste.",
    "arquivo2.txt": "Este e outro arquivo de teste."
}

for nome, conteudo in arquivos.items():
    arquivo = PASTA_TESTE / nome

    if not arquivo.exists():
        arquivo.write_text(conteudo, encoding="utf-8")

    # Criando uma copia de seguranca
    shutil.copy2(arquivo, PASTA_BACKUP / nome)

print("Simulacao concluida!")
print("Arquivos de teste e backups preparados.")

