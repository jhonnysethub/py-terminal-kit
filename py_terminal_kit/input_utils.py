"""
input_utils.py

Módulo responsável pelas funções de entrada de dados da
biblioteca Py Terminal Kit.

Fornece funções para leitura de valores com validação,
garantindo que a entrada do usuário seja compatível com
o tipo esperado.
"""


def input_int(mensagem: str) -> int:
    """
    Solicita ao usuário um número inteiro.

    A função continuará solicitando um valor até que
    um número inteiro válido seja informado.

    Args:
        mensagem (str): Mensagem exibida ao usuário.

    Returns:
        int: Número inteiro informado.

    Example:
        >>> idade = input_int("Idade: ")
    """
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def input_float(mensagem: str) -> float:
    """
    Solicita ao usuário um número decimal.

    Aceita tanto ponto (.) quanto vírgula (,)
    como separador decimal.

    Args:
        mensagem (str): Mensagem exibida ao usuário.

    Returns:
        float: Número decimal informado.

    Example:
        >>> salario = input_float("Salário: ")
    """
    while True:
        try:
            valor = input(mensagem).replace(",", ".")
            return float(valor)
        except ValueError:
            print("Entrada inválida. Digite um número decimal.")


def input_text(mensagem: str) -> str:
    """
    Solicita ao usuário um texto não vazio.

    Espaços em branco nas extremidades são removidos
    automaticamente.

    Args:
        mensagem (str): Mensagem exibida ao usuário.

    Returns:
        str: Texto informado pelo usuário.

    Example:
        >>> nome = input_text("Nome: ")
    """
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("A entrada não pode estar vazia.")


def input_confirm(mensagem: str = "Confirmar? (S/N): ") -> bool:
    """
    Solicita uma confirmação do usuário.

    Aceita apenas "S", "s", "N" ou "n".

    Args:
        mensagem (str): Mensagem exibida ao usuário.

    Returns:
        bool:
            True para "S".
            False para "N".

    Example:
        >>> if input_confirm():
        ...     print("Confirmado")
    """
    while True:
        resposta = input(mensagem).strip().lower()

        if resposta in ("s", "sim"):
            return True

        if resposta in ("n", "nao", "não"):
            return False

        print("Resposta inválida. Digite S para Sim ou N para Não.")