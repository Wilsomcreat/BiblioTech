
"""
Projeto: BiblioTech
Disciplina: Projeto Integrado - Arquitetura de Dados
Módulo: interface.py

Descrição:
Responsável pela construção e apresentação da interface
visual do sistema de gerenciamento de biblioteca,
utilizando os recursos da biblioteca Rich.

Versão: 1.0
Ano: 2026
"""

# ==========================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# ==========================================================

from datetime import datetime, date

from biblioteca import Biblioteca
from modelos.livro import Livro
from modelos.usuario import Usuario

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.align import Align
from rich.text import Text


# Instancia o console responsável pela exibição dos
# elementos visuais e das mensagens do sistema.
console = Console()


# ==========================================================
# INTERFACE DO MENU PRINCIPAL
# ==========================================================

def exibir_menu(biblioteca: Biblioteca) -> None:
    """
    Apresenta o menu principal do sistema BiblioTech.

    Organiza o cabeçalho, a data e a hora,
    os indicadores reais e as opções de navegação.

    Parâmetros:
        biblioteca: Instância responsável pelos dados
        e pelas regras de negócio do sistema.
    """

    # Limpa o terminal antes de apresentar a interface,
    # evitando o acúmulo de informações na tela.
    console.clear()

    # ------------------------------------------------------
    # CABEÇALHO E IDENTIDADE VISUAL
    # ------------------------------------------------------

    # Define o título, a cor e o alinhamento do sistema.
    titulo = Text(
        "B I B L I O T E C H",
        style="bold bright_cyan",
        justify="center"
    )

    # Apresenta o título dentro de um painel formatado,
    # acompanhado da identificação do sistema.
    console.print(
        Panel(
            titulo,
            subtitle="Sistema Integrado de Gestão de Biblioteca",
            border_style="bright_cyan",
            padding=(1, 2)
        )
    )

    # ------------------------------------------------------
    # DATA E HORA DO SISTEMA
    # ------------------------------------------------------

    # Obtém a data e a hora atuais e aplica o formato
    # brasileiro de apresentação.
    data_atual = datetime.now().strftime("%d/%m/%Y - %H:%M")

    # Posiciona a informação à direita do terminal.
    console.print(
        Align.right(f"[dim]{data_atual}[/dim]")
    )

    # ------------------------------------------------------
    # PAINEL DE INDICADORES
    # ------------------------------------------------------

    # Cria uma tabela que ocupa a largura disponível
    # no terminal para apresentar os indicadores.
    indicadores = Table(expand=True)

    # Define as colunas e centraliza suas informações.
    indicadores.add_column("LIVROS", justify="center")
    indicadores.add_column("USUÁRIOS", justify="center")
    indicadores.add_column("EMPRÉSTIMOS ATIVOS", justify="center")

    # Obtém os indicadores reais da biblioteca.
    dados = biblioteca.gerar_indicadores()

    # Apresenta as quantidades atualizadas do sistema.
    indicadores.add_row(
        f"[bold cyan]{dados['total_livros']}[/]",
        f"[bold magenta]{dados['total_usuarios']}[/]",
        f"[bold green]{dados['emprestimos_ativos']}[/]"
    )

    console.print(indicadores)

    # ------------------------------------------------------
    # OPÇÕES DE NAVEGAÇÃO
    # ------------------------------------------------------

    # Organiza as funcionalidades em categorias,
    # utilizando cores distintas para facilitar
    # a identificação das operações disponíveis.
    menu = """
[bold cyan]GERENCIAMENTO DE CADASTROS[/]

[cyan]01[/]  Cadastrar livros
[cyan]02[/]  Cadastrar usuários

[bold magenta]CONTROLE DE CIRCULAÇÃO[/]

[magenta]03[/]  Realizar empréstimo
[magenta]04[/]  Realizar devolução

[bold green]CONSULTAS E INFORMAÇÕES[/]

[green]05[/]  Consultar acervo
[green]06[/]  Gerar relatórios

[bold red]00[/]  Encerrar sistema
"""

    # Insere as opções em um painel com bordas,
    # título e espaçamento interno padronizado.
    console.print(
        Panel(
            menu,
            title="[bold]MENU PRINCIPAL[/]",
            border_style="bright_blue",
            padding=(0, 3)
        )
    )

    # ------------------------------------------------------
    # RODAPÉ DO SISTEMA
    # ------------------------------------------------------

    # Exibe a indicação de inicialização e a versão
    # atual do projeto.
    console.print(
        "[green]● Sistema iniciado[/] | "
        "[dim]Versão 1.0[/]"
    )


# ==========================================================
# ENTRADA DE DADOS E OPERAÇÕES DO MENU
# ==========================================================



def ler_texto(rotulo: str) -> str:
    """Solicita um campo textual obrigatório."""
    valor = console.input(f"{rotulo}: ").strip()
    if not valor:
        raise ValueError("O campo não pode estar vazio.")
    return valor


def ler_inteiro(rotulo: str) -> int:
    """Converte a entrada em um número inteiro."""
    try:
        return int(ler_texto(rotulo))
    except ValueError as erro:
        raise ValueError(f"Informe um número inteiro para {rotulo}.") from erro


def cadastrar_livro(biblioteca: Biblioteca) -> None:
    """Coleta os dados e cadastra um livro no acervo."""
    console.print("[bold cyan]CADASTRO DE LIVROS[/]")
    livro = Livro(
        ler_inteiro("Identificador do livro"),
        ler_texto("Título"),
        ler_texto("Autor"),
        ler_inteiro("Ano de publicação"),
        ler_inteiro("Quantidade de exemplares")
    )
    biblioteca.cadastrar_livro(livro)


def cadastrar_usuario(biblioteca: Biblioteca) -> None:
    """Coleta os dados e cadastra um usuário."""
    console.print("[bold cyan]CADASTRO DE USUÁRIOS[/]")
    usuario = Usuario(
        ler_texto("Nome"),
        ler_texto("Identificação"),
        ler_texto("Contato")
    )
    biblioteca.cadastrar_usuario(usuario)


def realizar_emprestimo(biblioteca: Biblioteca) -> None:
    """Registra um empréstimo com a data atual."""
    console.print("[bold magenta]REALIZAR EMPRÉSTIMO[/]")
    biblioteca.registrar_emprestimo(
        ler_inteiro("Identificador do livro"),
        ler_texto("Identificação do usuário"),
        date.today()
    )


def realizar_devolucao(biblioteca: Biblioteca) -> None:
    """Registra uma devolução com a data atual."""
    console.print("[bold magenta]REALIZAR DEVOLUÇÃO[/]")
    biblioteca.registrar_devolucao(
        ler_inteiro("Identificador do livro"),
        ler_texto("Identificação do usuário"),
        date.today()
    )


# ==========================================================
# CONSULTAS E RELATÓRIOS
# ==========================================================


def exibir_livros(livros: list[Livro], titulo: str) -> None:
    """Apresenta os livros e as quantidades de exemplares."""
    tabela = Table(title=titulo, expand=True)
    for coluna in ("ID", "Título", "Autor", "Ano", "Total", "Disponíveis", "Emprestados"):
        tabela.add_column(coluna)
    for livro in livros:
        tabela.add_row(
            str(livro.id_livro), Text(livro.titulo), Text(livro.autor),
            str(livro.ano_publicacao), str(livro.copias_totais),
            str(livro.copias_disponiveis),
            str(livro.copias_totais - livro.copias_disponiveis)
        )
    console.print(tabela)
    if not livros:
        console.print("Nenhum livro encontrado.", style="yellow")


def consultar_acervo(biblioteca: Biblioteca) -> None:
    """Permite consultar o acervo por título, autor ou ano."""
    console.print("[bold green]CONSULTAR ACERVO[/]")
    console.print("1 - Título | 2 - Autor | 3 - Ano | 0 - Voltar")
    opcao = console.input("Escolha: ").strip()
    if opcao == "0":
        return
    if opcao == "1":
        livros = biblioteca.consultar_por_titulo(ler_texto("Título"))
    elif opcao == "2":
        livros = biblioteca.consultar_por_autor(ler_texto("Autor"))
    elif opcao == "3":
        livros = biblioteca.consultar_por_ano(ler_inteiro("Ano"))
    else:
        raise ValueError("Opção de consulta inválida.")
    exibir_livros(livros, "Resultado da consulta")


def gerar_relatorios(biblioteca: Biblioteca) -> None:
    """Apresenta os indicadores e os registros da biblioteca."""
    console.print("[bold green]RELATÓRIOS DA BIBLIOTECA[/]")
    indicadores = Table(title="Indicadores gerais", expand=True)
    indicadores.add_column("Indicador")
    indicadores.add_column("Quantidade", justify="right")
    rotulos = {
        "total_livros": "Títulos cadastrados",
        "total_usuarios": "Usuários cadastrados",
        "total_copias": "Total de exemplares",
        "copias_disponiveis": "Exemplares disponíveis",
        "copias_emprestadas": "Exemplares emprestados",
        "emprestimos_ativos": "Empréstimos ativos",
        "total_emprestimos": "Total de empréstimos"
    }
    for chave, valor in biblioteca.gerar_indicadores().items():
        indicadores.add_row(rotulos[chave], str(valor))
    console.print(indicadores)
    exibir_livros(biblioteca.listar_livros_disponiveis(), "Livros disponíveis")
    exibir_livros(biblioteca.listar_livros_emprestados(), "Livros emprestados")

    usuarios = Table(title="Usuários cadastrados", expand=True)
    for coluna in ("Identificação", "Nome", "Contato"):
        usuarios.add_column(coluna)
    for usuario in biblioteca.listar_usuarios():
        usuarios.add_row(Text(usuario.identificacao), Text(usuario.nome), Text(usuario.contato))
    console.print(usuarios)

    emprestimos = Table(title="Histórico de empréstimos", expand=True)
    for coluna in ("Livro (ID)", "Usuário", "Empréstimo", "Devolução", "Situação"):
        emprestimos.add_column(coluna)
    for registro in biblioteca.emprestimos:
        emprestimos.add_row(
            str(registro.identificador_livro), Text(registro.identificacao_usuario),
            registro.data_emprestimo.strftime("%d/%m/%Y"),
            registro.data_devolucao.strftime("%d/%m/%Y") if registro.data_devolucao else "—",
            "Ativo" if registro.ativo else "Encerrado"
        )
    console.print(emprestimos)
