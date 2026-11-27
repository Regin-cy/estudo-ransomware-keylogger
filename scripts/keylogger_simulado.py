
from pathlib import Path

# Arquivo onde sera salvo o texto de teste
ARQUIVO_LOG = Path("registro_simulado.txt")

print("=== Keylogger Educativo (Simulado) ===")
print("Digite um texto de exemplo.")
print("Digite 'sair' para encerrar.\n")

while True:
    texto = input("Texto: ")

    if texto.lower() == "sair":
        break

    with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")

print("\nSimulacao encerrada.")
print(f"Registro salvo em: {ARQUIVO_LOG}")

