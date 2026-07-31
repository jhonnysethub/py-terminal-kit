"""
messages.py

Módulo responsável pelas mensagens formatadas da
biblioteca Py Terminal Kit.

Fornece funções para exibição de mensagens de sucesso,
erro, alerta e informação utilizando cores ANSI e ícones.
"""

# Códigos ANSI
_RESET = "\033[0m"

_VERDE = "\033[92m"
_VERMELHO = "\033[91m"
_AMARELO = "\033[93m"
_AZUL = "\033[94m"

_NEGRITO = "\033[1m"


def sucesso(texto: str) -> None:
    """
    Exibe uma mensagem de sucesso.

    Args:
        texto (str): Mensagem a ser exibida.

    Example:
        >>> sucesso("Cadastro realizado!")
        ✔ Cadastro realizado!
    """
    print(f"{_VERDE}{_NEGRITO}✔ {texto}{_RESET}")


def erro(texto: str) -> None:
    """
    Exibe uma mensagem de erro.

    Args:
        texto (str): Mensagem a ser exibida.

    Example:
        >>> erro("Arquivo não encontrado.")
        ✖ Arquivo não encontrado.
    """
    print(f"{_VERMELHO}{_NEGRITO}✖ {texto}{_RESET}")


def alerta(texto: str) -> None:
    """
    Exibe uma mensagem de alerta.

    Args:
        texto (str): Mensagem a ser exibida.

    Example:
        >>> alerta("Preencha todos os campos.")
        ⚠ Preencha todos os campos.
    """
    print(f"{_AMARELO}{_NEGRITO}⚠ {texto}{_RESET}")


def info(texto: str) -> None:
    """
    Exibe uma mensagem informativa.

    Args:
        texto (str): Mensagem a ser exibida.

    Example:
        >>> info("Sistema iniciado.")
        ℹ Sistema iniciado.
    """
    print(f"{_AZUL}{_NEGRITO}ℹ {texto}{_RESET}")