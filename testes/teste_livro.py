
"""
Projeto: BiblioTech
Disciplina: Projeto Integrado - Arquitetura de Dados
Módulo: testes/teste_livro.py

Descrição:
Responsável pela realização dos testes automatizados
da classe Livro, verificando seus atributos, métodos,
regras de validação e tratamento de exceções.

Versão: 1.0
Ano: 2026
"""

# ==========================================================
# IMPORTAÇÃO DAS BIBLIOTECAS E DOS MÓDULOS
# ==========================================================

import unittest
from datetime import datetime

from modelos.livro import Livro


# ==========================================================
# CLASSE DE TESTES
# ==========================================================

class TesteLivro(unittest.TestCase):
    """
    Reúne os testes unitários da classe Livro.
    """

    # ------------------------------------------------------
    # CONFIGURAÇÃO DO AMBIENTE DE TESTES
    # ------------------------------------------------------

    def setUp(self):
        """
        Cria um objeto Livro antes de cada teste,
        garantindo a independência entre as operações.
        """

        self.livro = Livro(
            id_livro=1,
            titulo="Dom Casmurro",
            autor="Machado de Assis",
            ano_publicacao=1899,
            copias_totais=3
        )

    # ------------------------------------------------------
    # TESTE DE CADASTRO
    # ------------------------------------------------------

    def test_cadastro_livro(self):
        """Verifica os atributos do livro cadastrado."""

        self.assertEqual(self.livro.id_livro, 1)
        self.assertEqual(self.livro.titulo, "Dom Casmurro")
        self.assertEqual(self.livro.autor, "Machado de Assis")
        self.assertEqual(self.livro.ano_publicacao, 1899)
        self.assertEqual(self.livro.copias_totais, 3)
        self.assertEqual(self.livro.copias_disponiveis, 3)

    # ------------------------------------------------------
    # TESTE DE DISPONIBILIDADE
    # ------------------------------------------------------

    def test_disponibilidade(self):
        """Verifica a existência de exemplares disponíveis."""

        self.assertTrue(
            self.livro.verificar_disponibilidade()
        )

    # ------------------------------------------------------
    # TESTE DE EMPRÉSTIMO
    # ------------------------------------------------------

    def test_emprestimo(self):
        """Verifica a redução do estoque após empréstimo."""

        self.livro.emprestar()

        self.assertEqual(self.livro.copias_disponiveis, 2)

    # ------------------------------------------------------
    # TESTE DE DEVOLUÇÃO
    # ------------------------------------------------------

    def test_devolucao(self):
        """Verifica a atualização do estoque após devolução."""

        self.livro.emprestar()
        self.livro.devolver()

        self.assertEqual(self.livro.copias_disponiveis, 3)

    # ------------------------------------------------------
    # TESTE DE EMPRÉSTIMO INDISPONÍVEL
    # ------------------------------------------------------

    def test_emprestimo_indisponivel(self):
        """Verifica o bloqueio de empréstimos sem estoque."""

        # Realiza o empréstimo de todos os exemplares.
        for _ in range(3):
            self.livro.emprestar()

        self.assertFalse(
            self.livro.verificar_disponibilidade()
        )

        # Confirma que um novo empréstimo gera uma exceção.
        with self.assertRaises(ValueError):
            self.livro.emprestar()

        self.assertEqual(self.livro.copias_disponiveis, 0)

    # ------------------------------------------------------
    # TESTE DE DEVOLUÇÃO INDEVIDA
    # ------------------------------------------------------

    def test_devolucao_indevida(self):
        """Impede devoluções quando não há cópias emprestadas."""

        with self.assertRaises(ValueError):
            self.livro.devolver()

        self.assertEqual(self.livro.copias_disponiveis, 3)

    # ------------------------------------------------------
    # TESTES DE VALIDAÇÃO DOS DADOS
    # ------------------------------------------------------

    def test_identificador_invalido(self):
        """Verifica a rejeição de identificadores inválidos."""

        with self.assertRaises(ValueError):
            Livro(0, "Livro", "Autor", 2020, 3)

    def test_titulo_invalido(self):
        """Verifica a rejeição de títulos vazios."""

        with self.assertRaises(ValueError):
            Livro(1, "", "Autor", 2020, 3)

    def test_autor_invalido(self):
        """Verifica a rejeição de autores não informados."""

        with self.assertRaises(ValueError):
            Livro(1, "Livro", " ", 2020, 3)

    def test_ano_invalido(self):
        """Verifica a rejeição de anos fora dos limites."""

        for ano in (0, datetime.now().year + 1):
            with self.subTest(ano=ano):
                with self.assertRaises(ValueError):
                    Livro(1, "Livro", "Autor", ano, 3)

    def test_quantidade_invalida(self):
        """Verifica a rejeição de quantidades inválidas."""

        for quantidade in (0, -1):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(ValueError):
                    Livro(
                        1, "Livro", "Autor", 2020, quantidade
                    )

    # ------------------------------------------------------
    # TESTE DE CONVERSÃO DOS DADOS
    # ------------------------------------------------------

    def test_conversao_dicionario(self):
        """Verifica a conversão dos atributos em dicionário."""

        dados_esperados = {
            "id_livro": 1,
            "titulo": "Dom Casmurro",
            "autor": "Machado de Assis",
            "ano_publicacao": 1899,
            "copias_totais": 3,
            "copias_disponiveis": 3
        }

        self.assertEqual(
            self.livro.to_dict(),
            dados_esperados
        )


# ==========================================================
# EXECUÇÃO DOS TESTES
# ==========================================================

if __name__ == "__main__":
    unittest.main(verbosity=2)
