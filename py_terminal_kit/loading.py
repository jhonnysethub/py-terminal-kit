"""
loading.py

Módulo responsável pelos efeitos visuais de carregamento da
biblioteca Py Terminal Kit.

Fornece uma barra de progresso e um spinner animado para
simular operações em andamento em aplicações de terminal.
"""

import itertools
import sys
import time


def barra_progresso(duracao: float = 2.0, largura: int = 30) -> None:
    """
    Exibe uma barra de progresso animada.

    Args:
        duracao (float): Tempo total da animação em segundos.
        largura (int): Largura da barra de progresso.

    Example:
        >>> barra_progresso()

        Carregando...
        [██████████████████████████████] 100%
    """
    if duracao <= 0:
        duracao = 0.1

    if largura <= 0:
        largura = 30

    print("Carregando...")

    intervalo = duracao / 100

    for porcentagem in range(101):
        preenchido = int((porcentagem / 100) * largura)
        barra = "█" * preenchido + "-" * (largura - preenchido)

        print(f"\r[{barra}] {porcentagem:3d}%", end="", flush=True)
        time.sleep(intervalo)

    print()


def spinner(mensagem: str = "Carregando", duracao: float = 2.0) -> None:
    """
    Exibe um spinner animado durante um período de tempo.

    Args:
        mensagem (str): Texto exibido ao lado da animação.
        duracao (float): Tempo da animação em segundos.

    Example:
        >>> spinner("Salvando", 3)

        Salvando |
        Salvando /
        Salvando -
        Salvando \\
    """
    if duracao <= 0:
        duracao = 0.1

    simbolos = itertools.cycle(["|", "/", "-", "\\"])

    fim = time.time() + duracao

    while time.time() < fim:
        sys.stdout.write(f"\r{mensagem} {next(simbolos)}")
        sys.stdout.flush()
        time.sleep(0.1)

    sys.stdout.write(f"\r{mensagem} ✔\n")
    sys.stdout.flush()