
from pathlib import Path
import shutil

# Pastas utilizadas na simulacao
PASTA_TESTE = Path("arquivos_teste")
PASTA_BACKUP = Path("backups")

# Verifica se existe uma copia de seguranca
if not PASTA_BACKUP.exists():
    print("Erro: pasta de backup nao encontrada.")
else:
    PASTA_TESTE.mkdir(exist_ok=True)

    for arquivo in PASTA_BACKUP.iterdir():
        if arquivo.is_file():
            destino = PASTA_TESTE / arquivo.name
            shutil.copy2(arquivo, destino)
            print(f"Arquivo recuperado: {arquivo.name}")

    print("\nRecuperacao concluida!")

