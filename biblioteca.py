
# Projeto BiblioTech
# Módulo: biblioteca.py
# Descrição: Gerenciamento das regras de negócio da biblioteca.

from datetime import date

from modelos.livro import Livro
from modelos.usuario import Usuario
from modelos.emprestimo import Emprestimo


class Biblioteca:
    """Gerencia o acervo, os usuários e os empréstimos."""

    def __init__(self):
        """Inicializa as estruturas de armazenamento em memória."""

        # Armazena os livros pelo identificador inteiro.
        self.livros: dict[int, Livro] = {}

        # Armazena os usuários pelo número de identificação.
        self.usuarios: dict[str, Usuario] = {}

        # Armazena os registros de empréstimos.
        self.emprestimos: list[Emprestimo] = []

    def cadastrar_livro(self, livro: Livro) -> None:
        """Adiciona um novo livro ao acervo da biblioteca."""

        # Verifica se o objeto pertence à classe Livro.
        if not isinstance(livro, Livro):
            raise ValueError("O objeto informado não é um livro válido.")

        # Impede o cadastro de identificadores duplicados.
        if livro.id_livro in self.livros:
            raise ValueError("Já existe um livro com esse identificador.")

        # Adiciona o livro ao dicionário do acervo.
        self.livros[livro.id_livro] = livro

    def cadastrar_usuario(self, usuario: Usuario) -> None:
        """Adiciona um novo usuário à biblioteca."""

        # Verifica se o objeto pertence à classe Usuario.
        if not isinstance(usuario, Usuario):
            raise ValueError("O objeto informado não é um usuário válido.")

        # Impede o cadastro de identificações duplicadas.
        if usuario.identificacao in self.usuarios:
            raise ValueError("Já existe um usuário com essa identificação.")

        # Adiciona o usuário ao dicionário de cadastros.
        self.usuarios[usuario.identificacao] = usuario




    def registrar_emprestimo(
        self,
        id_livro: int,
        identificacao_usuario: str,
        data_emprestimo: date
    ) -> Emprestimo:
        """Registra um empréstimo e atualiza o estoque."""

        # Valida os dados do empréstimo.
        emprestimo = Emprestimo(
            id_livro,
            identificacao_usuario,
            data_emprestimo
        )

        # Verifica a existência do livro e do usuário.
        if id_livro not in self.livros:
            raise ValueError("Livro não cadastrado.")

        if emprestimo.identificacao_usuario not in self.usuarios:
            raise ValueError("Usuário não cadastrado.")

        livro = self.livros[id_livro]

        # Verifica a disponibilidade de exemplares.
        if not livro.verificar_disponibilidade():
            raise ValueError("Livro indisponível para empréstimo.")

        # Atualiza o estoque e registra o empréstimo.
        livro.emprestar()
        self.emprestimos.append(emprestimo)

        return emprestimo

    def registrar_devolucao(
        self,
        id_livro: int,
        identificacao_usuario: str,
        data_devolucao: date
    ) -> Emprestimo:
        """Registra uma devolução e atualiza o estoque."""

        # Valida os dados informados.
        if type(id_livro) is not int or id_livro <= 0:
            raise ValueError("Identificador do livro inválido.")

        if not isinstance(identificacao_usuario, str):
            raise ValueError("Identificação do usuário inválida.")

        identificacao_usuario = identificacao_usuario.strip()

        if not identificacao_usuario:
            raise ValueError("Identificação do usuário inválida.")

        if type(data_devolucao) is not date:
            raise ValueError("Data de devolução inválida.")

        # Localiza o livro e o usuário cadastrados.
        if id_livro not in self.livros:
            raise ValueError("Livro não cadastrado.")

        if identificacao_usuario not in self.usuarios:
            raise ValueError("Usuário não cadastrado.")

        livro = self.livros[id_livro]

        # Localiza um empréstimo ativo correspondente.
        for emprestimo in self.emprestimos:
            if (
                emprestimo.identificador_livro == id_livro
                and emprestimo.identificacao_usuario == identificacao_usuario
                and emprestimo.ativo
            ):
                # Verifica a consistência do estoque.
                if livro.copias_disponiveis >= livro.copias_totais:
                    raise ValueError("Inconsistência no estoque.")

                # Encerra o empréstimo e devolve o exemplar.
                emprestimo.registrar_devolucao(data_devolucao)
                livro.devolver()

                return emprestimo

        raise ValueError("Nenhum empréstimo ativo encontrado.")




    def consultar_por_titulo(self, titulo: str) -> list[Livro]:
        """Localiza livros pelo título ou parte dele."""

        # Valida o termo informado.
        if not isinstance(titulo, str) or not titulo.strip():
            raise ValueError("Informe um título válido.")

        termo = titulo.strip().casefold()

        # Retorna os livros que correspondem à pesquisa.
        return [
            livro for livro in self.livros.values()
            if termo in livro.titulo.casefold()
        ]

    def consultar_por_autor(self, autor: str) -> list[Livro]:
        """Localiza livros pelo nome do autor ou parte dele."""

        # Valida o nome informado.
        if not isinstance(autor, str) or not autor.strip():
            raise ValueError("Informe um autor válido.")

        termo = autor.strip().casefold()

        # Retorna os livros do autor pesquisado.
        return [
            livro for livro in self.livros.values()
            if termo in livro.autor.casefold()
        ]

    def consultar_por_ano(self, ano: int) -> list[Livro]:
        """Localiza livros pelo ano de publicação."""

        # Valida o ano informado.
        if type(ano) is not int or not 1 <= ano <= date.today().year:
            raise ValueError("Informe um ano de publicação válido.")

        # Retorna os livros publicados no ano informado.
        return [
            livro for livro in self.livros.values()
            if livro.ano_publicacao == ano
        ]



    def listar_livros_disponiveis(self) -> list[Livro]:
        """Retorna os livros com exemplares disponíveis."""

        return [
            livro for livro in self.livros.values()
            if livro.verificar_disponibilidade()
        ]

    def listar_livros_emprestados(self) -> list[Livro]:
        """Retorna os livros com exemplares emprestados."""

        return [
            livro for livro in self.livros.values()
            if livro.copias_disponiveis < livro.copias_totais
        ]

    def listar_usuarios(self) -> list[Usuario]:
        """Retorna todos os usuários cadastrados."""

        return list(self.usuarios.values())

    def listar_emprestimos_ativos(self) -> list[Emprestimo]:
        """Retorna os empréstimos que ainda estão ativos."""

        return [
            emprestimo for emprestimo in self.emprestimos
            if emprestimo.ativo
        ]

    def gerar_indicadores(self) -> dict:
        """Calcula os indicadores gerais da biblioteca."""

        # Calcula as quantidades de exemplares.
        total_copias = sum(
            livro.copias_totais
            for livro in self.livros.values()
        )

        copias_disponiveis = sum(
            livro.copias_disponiveis
            for livro in self.livros.values()
        )

        # Organiza os indicadores em um dicionário.
        return {
            "total_livros": len(self.livros),
            "total_usuarios": len(self.usuarios),
            "total_copias": total_copias,
            "copias_disponiveis": copias_disponiveis,
            "copias_emprestadas": total_copias - copias_disponiveis,
            "emprestimos_ativos": len(self.listar_emprestimos_ativos()),
            "total_emprestimos": len(self.emprestimos)
        }
