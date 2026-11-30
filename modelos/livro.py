
"""
Projeto: BiblioTech
Disciplina: Projeto Integrado - Arquitetura de Dados
Módulo: modelos/livro.py

Descrição:
Responsável pela representação dos livros cadastrados
no sistema, incluindo seus atributos, validações
e operações de controle de disponibilidade.

Versão: 1.0
Ano: 2026
"""

# ==========================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# ==========================================================

from datetime import datetime


# ==========================================================
# CLASSE LIVRO
# ==========================================================

class Livro:
    """
    Representa um livro pertencente ao acervo da biblioteca.

    Armazena as informações bibliográficas e realiza
    o controle da quantidade de cópias disponíveis.
    """

    # ------------------------------------------------------
    # MÉTODO CONSTRUTOR
    # ------------------------------------------------------

    def __init__(
        self,
        id_livro: int,
        titulo: str,
        autor: str,
        ano_publicacao: int,
        copias_totais: int
    ):
        """
        Inicializa um objeto da classe Livro.

        Parâmetros:
            id_livro: Identificador único do livro.
            titulo: Título da obra.
            autor: Nome do autor.
            ano_publicacao: Ano de publicação da obra.
            copias_totais: Quantidade total de exemplares.

        Exceções:
            ValueError: Caso os dados sejam inválidos.
        """

        # Valida os dados antes de criar o objeto.
        if id_livro <= 0:
            raise ValueError("Identificador inválido.")

        if not titulo.strip():
            raise ValueError("O título não pode estar vazio.")

        if not autor.strip():
            raise ValueError("O autor não pode estar vazio.")

        if not 1 <= ano_publicacao <= datetime.now().year:
            raise ValueError("Ano de publicação inválido.")

        if copias_totais <= 0:
            raise ValueError(
                "A quantidade de cópias deve ser positiva."
            )

        # Armazena os atributos do livro.
        self.id_livro = id_livro
        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.ano_publicacao = ano_publicacao
        self.copias_totais = copias_totais

        # Inicialmente, todos os exemplares estão disponíveis.
        self.copias_disponiveis = copias_totais

    # ------------------------------------------------------
    # VERIFICAÇÃO DE DISPONIBILIDADE
    # ------------------------------------------------------

    def verificar_disponibilidade(self) -> bool:
        """
        Verifica se existe algum exemplar disponível.

        Retorno:
            True: Existe pelo menos uma cópia disponível.
            False: Não existem cópias disponíveis.
        """

        return self.copias_disponiveis > 0

    # ------------------------------------------------------
    # CONTROLE DE EMPRÉSTIMO
    # ------------------------------------------------------

    def emprestar(self) -> None:
        """
        Reduz a quantidade de exemplares disponíveis.

        Exceções:
            ValueError: Caso não existam cópias disponíveis.
        """

        # Impede empréstimos quando o estoque está vazio.
        if not self.verificar_disponibilidade():
            raise ValueError("Livro indisponível para empréstimo.")

        self.copias_disponiveis -= 1

    # ------------------------------------------------------
    # CONTROLE DE DEVOLUÇÃO
    # ------------------------------------------------------

    def devolver(self) -> None:
        """
        Atualiza a quantidade disponível após uma devolução.

        Exceções:
            ValueError: Caso a quantidade disponível já
            corresponda ao total de exemplares.
        """

        # Impede que o estoque ultrapasse a quantidade total.
        if self.copias_disponiveis >= self.copias_totais:
            raise ValueError("Não há exemplares emprestados.")

        self.copias_disponiveis += 1

    # ------------------------------------------------------
    # CONVERSÃO DOS DADOS
    # ------------------------------------------------------

    def to_dict(self) -> dict:
        """
        Converte os atributos do livro em um dicionário.

        Retorno:
            Dicionário contendo os dados do objeto.

        Essa estrutura será utilizada posteriormente
        no armazenamento permanente das informações.
        """

        return {
            "id_livro": self.id_livro,
            "titulo": self.titulo,
            "autor": self.autor,
            "ano_publicacao": self.ano_publicacao,
            "copias_totais": self.copias_totais,
            "copias_disponiveis": self.copias_disponiveis
        }
