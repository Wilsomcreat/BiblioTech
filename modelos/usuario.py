
# Projeto BiblioTech
# Módulo: usuario.py
# Descrição: Modelagem e validação dos usuários da biblioteca.


class Usuario:
    """Representa um usuário cadastrado na biblioteca."""

    def __init__(
        self,
        nome: str,
        identificacao: str,
        contato: str
    ):
        """Inicializa e valida os dados do usuário."""

        # Validação do nome.
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome não pode ser vazio ou inválido.")

        # Validação do número de identificação.
        if not isinstance(identificacao, str) or not identificacao.strip():
            raise ValueError("A identificação não pode ser vazia ou inválida.")

        # Validação das informações de contato.
        if not isinstance(contato, str) or not contato.strip():
            raise ValueError("O contato não pode ser vazio ou inválido.")

        # Armazenamento dos atributos do usuário.
        self.nome = nome.strip()
        self.identificacao = identificacao.strip()
        self.contato = contato.strip()

    def para_dicionario(self) -> dict:
        """Converte os dados do usuário em um dicionário."""

        return {
            "nome": self.nome,
            "identificacao": self.identificacao,
            "contato": self.contato
        }
