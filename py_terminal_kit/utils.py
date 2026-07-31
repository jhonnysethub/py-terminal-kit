"""
utils.py

Módulo responsável pelas funções utilitárias da
biblioteca Py Terminal Kit.

Contém funções auxiliares para limpeza do terminal
e pausa da execução do programa.
"""

import os


def limpar_tela() -> None:
    """
    Limpa a tela do terminal.

    Compatível com Windows, Linux e macOS.

    Example:
        >>> limpar_tela()
    """
    os.system("cls" if os.name == "nt" else "clear")


def pausar(mensagem: str = "Pressione ENTER para continuar...") -> None:
    """
    Pausa a execução do programa até que o usuário
    pressione ENTER.

    Args:
        mensagem (str): Mensagem exibida ao usuário.

    Example:
        >>> pausar()
    """
    input(mensagem)