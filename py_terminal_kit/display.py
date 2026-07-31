"""
display.py

Módulo responsável pelos componentes visuais da biblioteca
Py Terminal Kit.

Contém funções para exibição de títulos, subtítulos,
linhas decorativas e menus de terminal.
"""


def linha(tamanho: int = 50, caractere: str = "-") -> None:
    """
    Exibe uma linha horizontal.

    Args:
        tamanho (int): Quantidade de caracteres da linha.
        caractere (str): Caractere utilizado para formar a linha.

    Example:
        >>> linha()
        --------------------------------------------------
    """
    print(caractere * tamanho)


def titulo(texto: str, largura: int = 50) -> None:
    """
    Exibe um título centralizado entre linhas decorativas.

    Args:
        texto (str): Texto do título.
        largura (int): Largura da moldura.

    Example:
        >>> titulo("Sistema Escolar")

        ==================================================
                  Sistema Escolar
        ==================================================
    """
    print("=" * largura)
    print(texto.center(largura))
    print("=" * largura)


def subtitulo(texto: str, largura: int = 50) -> None:
    """
    Exibe um subtítulo.

    Args:
        texto (str): Texto do subtítulo.
        largura (int): Largura da linha.

    Example:
        >>> subtitulo("Cadastro")

        ----------------- Cadastro -----------------
    """
    texto = f" {texto} "

    if len(texto) >= largura:
        print(texto)
        return

    restante = largura - len(texto)
    esquerda = restante // 2
    direita = restante - esquerda

    print("-" * esquerda + texto + "-" * direita)


def menu(opcoes: list[str]) -> int:
    """
    Exibe um menu numerado e retorna a opção escolhida.

    O usuário permanecerá no menu até informar uma opção válida.

    Args:
        opcoes (list[str]): Lista contendo as opções do menu.

    Returns:
        int: Número da opção selecionada.

    Example:
        >>> opcao = menu([
        ...     "Cadastrar",
        ...     "Listar",
        ...     "Sair"
        ... ])

        1 - Cadastrar
        2 - Listar
        3 - Sair

        Escolha uma opção:
    """

    if not opcoes:
        raise ValueError("A lista de opções não pode estar vazia.")

    for indice, opcao in enumerate(opcoes, start=1):
        print(f"{indice} - {opcao}")

    while True:
        try:
            escolha = int(input("\nEscolha uma opção: "))

            if 1 <= escolha <= len(opcoes):
                return escolha

            print(f"Opção inválida. Digite um número entre 1 e {len(opcoes)}.")

        except ValueError:
            print("Entrada inválida. Digite apenas números.")