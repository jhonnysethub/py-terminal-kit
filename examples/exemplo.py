from pathlib import Path
import sys

# Adiciona a raiz do projeto ao caminho de importação
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from py_terminal_kit import *


def main():
    limpar_tela()

    titulo("Py Terminal Kit")

    info("Bem-vindo ao sistema de demonstração!")

    linha()

    nome = input_text("Nome: ")
    idade = input_int("Idade: ")
    altura = input_float("Altura (m): ")

    linha()

    spinner("Processando dados", 2)

    barra_progresso()

    sucesso("Dados cadastrados com sucesso!")

    print()

    subtitulo("Resumo")

    print(f"Nome   : {nome}")
    print(f"Idade  : {idade}")
    print(f"Altura : {altura:.2f} m")

    print()

    alerta("Este é apenas um sistema de demonstração.")

    if input_confirm("Deseja finalizar? (S/N): "):
        sucesso("Programa encerrado.")
    else:
        info("Retornando ao sistema...")

    pausar()


if __name__ == "__main__":
    main()