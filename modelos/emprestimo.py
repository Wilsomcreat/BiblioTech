
# Projeto BiblioTech
# Módulo: emprestimo.py
# Descrição: Modelagem e controle dos registros de empréstimos.

from datetime import date


class Emprestimo:
    """Representa um empréstimo realizado na biblioteca."""

    def __init__(
        self,
        identificador_livro: int,
        identificacao_usuario: str,
        data_emprestimo: date
    ):
        """Inicializa e valida os dados do empréstimo."""

        # Validação do identificador inteiro do livro.
        if type(identificador_livro) is not int or identificador_livro <= 0:
            raise ValueError("O identificador do livro é inválido.")

        # Validação da identificação do usuário.
        if not isinstance(identificacao_usuario, str) or not identificacao_usuario.strip():
            raise ValueError("A identificação do usuário é inválida.")

        # Validação da data do empréstimo.
        if type(data_emprestimo) is not date:
            raise ValueError("A data do empréstimo é inválida.")

        # Armazenamento dos atributos do empréstimo.
        self.identificador_livro = identificador_livro
        self.identificacao_usuario = identificacao_usuario.strip()
        self.data_emprestimo = data_emprestimo
        self.data_devolucao = None
        self.ativo = True

    def registrar_devolucao(self, data_devolucao: date):
        """Registra a devolução e encerra o empréstimo."""

        # Impede devoluções duplicadas.
        if not self.ativo:
            raise ValueError("Este empréstimo já foi encerrado.")

        # Validação da data de devolução.
        if type(data_devolucao) is not date:
            raise ValueError("A data de devolução é inválida.")

        if data_devolucao < self.data_emprestimo:
            raise ValueError(
                "A devolução não pode ser anterior ao empréstimo."
            )

        # Atualização da situação do empréstimo.
        self.data_devolucao = data_devolucao
        self.ativo = False

    def para_dicionario(self) -> dict:
        """Converte os dados do empréstimo em um dicionário."""

        return {
            "identificador_livro": self.identificador_livro,
            "identificacao_usuario": self.identificacao_usuario,
            "data_emprestimo": self.data_emprestimo.isoformat(),
            "data_devolucao": (
                self.data_devolucao.isoformat()
                if self.data_devolucao is not None
                else None
            ),
            "ativo": self.ativo
        }
