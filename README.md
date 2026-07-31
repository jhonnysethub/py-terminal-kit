# Py Terminal Kit

> **A lightweight Python library for building cleaner, more interactive terminal applications.**

**Py Terminal Kit** é uma biblioteca Python desenvolvida para simplificar a criação de aplicações de terminal, fornecendo componentes prontos para interface, validação de entradas, mensagens coloridas e animações de carregamento.

Com poucas linhas de código, você consegue criar aplicações muito mais organizadas e agradáveis para o usuário, sem precisar reimplementar funções básicas em cada projeto.

---

# 👀 Preview

```text
==================================================
                  Py Terminal Kit
==================================================

ℹ Bem-vindo ao sistema de demonstração!

--------------------------------------------------

Nome: Jhonny
Idade: 19
Altura (m): 1.78

Processando dados ✔

[██████████████████████████████] 100%

✔ Dados cadastrados com sucesso!

==================== Resumo ====================

Nome   : Jhonny
Idade  : 19
Altura : 1.78 m

⚠ Este é apenas um sistema de demonstração.

Deseja finalizar? (S/N):
```

---

# Funcionalidades

### Interface

- Títulos formatados
- Subtítulos
- Separadores
- Menus numerados

### Entrada de dados

- Inteiros com validação
- Decimais com validação
- Texto obrigatório
- Confirmações (Sim/Não)

###  Mensagens

- Sucesso
- Erro
- Alerta
- Informação

###  Feedback visual

- Barra de progresso
- Spinner de carregamento

###  Utilidades

- Limpeza do terminal
- Pausa da aplicação

---

#  Estrutura da Biblioteca

```
py-terminal-kit/
│
├── examples/
│   └── exemplo.py
│
├── py_terminal_kit/
│   ├── __init__.py
│   ├── display.py
│   ├── input_utils.py
│   ├── loading.py
│   ├── messages.py
│   └── utils.py
│
└── README.md
```

---

#  Como utilizar

Existem duas formas de utilizar a biblioteca.

---

# Método recomendado (Git Submodule)

Este projeto foi desenvolvido para ser consumido através de **Git Submodules**, conforme solicitado na atividade.

## 1. Entre no projeto onde deseja utilizar a biblioteca

```bash
cd meu-projeto
```

---

## 2. Adicione a biblioteca como Submodule

```bash
git submodule add https://github.com/SEU-USUARIO/py-terminal-kit.git libs/py-terminal-kit
```

O Git irá criar automaticamente a seguinte estrutura:

```
meu-projeto/
│
├── libs/
│   └── py-terminal-kit/
│       └── py_terminal_kit/
│
└── main.py
```

---

## 3. Adicione o caminho da biblioteca

No início do seu arquivo principal:

```python
from pathlib import Path
import sys

sys.path.insert(
    0,
    str(Path(__file__).parent / "libs" / "py-terminal-kit")
)

from py_terminal_kit import *
```

Pronto.

Agora todas as funções da biblioteca estarão disponíveis.

---

# Exemplo

```python
from pathlib import Path
import sys

sys.path.insert(
    0,
    str(Path(__file__).parent / "libs" / "py-terminal-kit")
)

from py_terminal_kit import *

titulo("Sistema")

info("Bem-vindo!")

nome = input_text("Nome: ")

sucesso(f"Olá, {nome}!")

pausar()
```

---

#  Documentação das Funções

## display.py

| Função | Descrição |
|---------|-----------|
| titulo() | Exibe um título centralizado |
| subtitulo() | Exibe um subtítulo |
| linha() | Exibe uma linha separadora |
| menu() | Cria um menu numerado |

---

## input_utils.py

| Função | Descrição |
|---------|-----------|
| input_text() | Solicita texto obrigatório |
| input_int() | Solicita um inteiro válido |
| input_float() | Solicita um decimal válido |
| input_confirm() | Solicita confirmação (S/N) |

---

## messages.py

| Função | Descrição |
|---------|-----------|
| sucesso() | Mensagem de sucesso |
| erro() | Mensagem de erro |
| alerta() | Mensagem de alerta |
| info() | Mensagem informativa |

---

## loading.py

| Função | Descrição |
|---------|-----------|
| spinner() | Exibe animação de carregamento |
| barra_progresso() | Exibe barra de progresso |

---

## utils.py

| Função | Descrição |
|---------|-----------|
| limpar_tela() | Limpa o terminal |
| pausar() | Aguarda o usuário pressionar ENTER |

---

# ▶ Executando o exemplo

Na raiz do projeto execute:

```bash
py examples/exemplo.py
```

O exemplo demonstra praticamente todas as funcionalidades da biblioteca.

---

#  Objetivo

O Py Terminal Kit foi criado para reduzir código repetitivo em aplicações de terminal, permitindo que o desenvolvedor foque na lógica do sistema enquanto a biblioteca cuida da interação com o usuário.

---

#  Autor

Desenvolvido por **Jhonny Emanoel**

Projeto desenvolvido para a disciplina de **DevOps**.