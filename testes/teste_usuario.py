
# Projeto BiblioTech
# Módulo: teste_usuario.py
# Descrição: Testes automatizados da classe Usuario.

import unittest
from modelos.usuario import Usuario


class TesteUsuario(unittest.TestCase):
    """Testa os atributos, métodos e validações da classe Usuario."""

    def setUp(self):
        """Prepara um usuário válido antes de cada teste."""

        self.usuario = Usuario(
            "Maria Silva",
            "001",
            "maria@example.com"
        )

    def test_criacao_usuario(self):
        """Verifica a criação e os atributos do usuário."""

        self.assertEqual(self.usuario.nome, "Maria Silva")
        self.assertEqual(self.usuario.identificacao, "001")
        self.assertEqual(self.usuario.contato, "maria@example.com")

    def test_nome_vazio(self):
        """Verifica se um nome vazio é rejeitado."""

        with self.assertRaises(ValueError):
            Usuario("", "001", "maria@example.com")

    def test_nome_invalido(self):
        """Verifica se um nome de tipo inválido é rejeitado."""

        with self.assertRaises(ValueError):
            Usuario(123, "001", "maria@example.com")

    def test_identificacao_vazia(self):
        """Verifica se uma identificação vazia é rejeitada."""

        with self.assertRaises(ValueError):
            Usuario("Maria Silva", "", "maria@example.com")

    def test_identificacao_invalida(self):
        """Verifica se uma identificação de tipo inválido é rejeitada."""

        with self.assertRaises(ValueError):
            Usuario("Maria Silva", 123, "maria@example.com")

    def test_contato_vazio(self):
        """Verifica se um contato vazio é rejeitado."""

        with self.assertRaises(ValueError):
            Usuario("Maria Silva", "001", "")

    def test_contato_invalido(self):
        """Verifica se um contato de tipo inválido é rejeitado."""

        with self.assertRaises(ValueError):
            Usuario("Maria Silva", "001", None)

    def test_remocao_espacos(self):
        """Verifica a remoção de espaços nos atributos."""

        usuario = Usuario(" Maria Silva ", " 001 ", " 11999999999 ")

        self.assertEqual(usuario.nome, "Maria Silva")
        self.assertEqual(usuario.identificacao, "001")
        self.assertEqual(usuario.contato, "11999999999")

    def test_campos_apenas_espacos(self):
        """Verifica a rejeição de campos contendo apenas espaços."""

        with self.assertRaises(ValueError):
            Usuario("   ", "001", "maria@example.com")

        with self.assertRaises(ValueError):
            Usuario("Maria Silva", "   ", "maria@example.com")

        with self.assertRaises(ValueError):
            Usuario("Maria Silva", "001", "   ")

    def test_para_dicionario(self):
        """Verifica a conversão dos atributos em dicionário."""

        esperado = {
            "nome": "Maria Silva",
            "identificacao": "001",
            "contato": "maria@example.com"
        }

        self.assertEqual(self.usuario.para_dicionario(), esperado)


if __name__ == "__main__":
    unittest.main()
