
# Projeto BiblioTech
# Módulo: teste_biblioteca.py
# Descrição: Testes de integração das regras de negócio.

import unittest
from datetime import date

from biblioteca import Biblioteca
from modelos.livro import Livro
from modelos.usuario import Usuario


class TesteBiblioteca(unittest.TestCase):
    """Valida a integração das funcionalidades da biblioteca."""

    def setUp(self):
        """Prepara os dados utilizados em cada teste."""

        self.biblioteca = Biblioteca()

        self.livro = Livro(
            1, "Dom Casmurro", "Machado de Assis", 1899, 2
        )

        self.usuario = Usuario(
            "Maria Silva", "U001", "maria@example.com"
        )

        self.biblioteca.cadastrar_livro(self.livro)
        self.biblioteca.cadastrar_usuario(self.usuario)

        self.data = date(2026, 11, 30)

    # TESTES DE CADASTRO

    def test_cadastro_livro(self):
        self.assertIn(1, self.biblioteca.livros)

    def test_cadastro_usuario(self):
        self.assertIn("U001", self.biblioteca.usuarios)

    def test_livro_duplicado(self):
        with self.assertRaises(ValueError):
            self.biblioteca.cadastrar_livro(self.livro)

    def test_usuario_duplicado(self):
        with self.assertRaises(ValueError):
            self.biblioteca.cadastrar_usuario(self.usuario)

    def test_objetos_invalidos(self):
        with self.assertRaises(ValueError):
            self.biblioteca.cadastrar_livro(None)

        with self.assertRaises(ValueError):
            self.biblioteca.cadastrar_usuario(None)

    # TESTES DE EMPRÉSTIMO

    def test_emprestimo(self):
        emprestimo = self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        self.assertTrue(emprestimo.ativo)
        self.assertEqual(self.livro.copias_disponiveis, 1)
        self.assertEqual(len(self.biblioteca.emprestimos), 1)

    def test_livro_nao_cadastrado(self):
        with self.assertRaises(ValueError):
            self.biblioteca.registrar_emprestimo(
                99, "U001", self.data
            )

    def test_usuario_nao_cadastrado(self):
        with self.assertRaises(ValueError):
            self.biblioteca.registrar_emprestimo(
                1, "U999", self.data
            )

        self.assertEqual(self.livro.copias_disponiveis, 2)

    def test_emprestimo_sem_estoque(self):
        for _ in range(2):
            self.biblioteca.registrar_emprestimo(
                1, "U001", self.data
            )

        with self.assertRaises(ValueError):
            self.biblioteca.registrar_emprestimo(
                1, "U001", self.data
            )

        self.assertEqual(self.livro.copias_disponiveis, 0)
        self.assertEqual(len(self.biblioteca.emprestimos), 2)

    # TESTES DE DEVOLUÇÃO

    def test_devolucao(self):
        self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        emprestimo = self.biblioteca.registrar_devolucao(
            1, "U001", self.data
        )

        self.assertFalse(emprestimo.ativo)
        self.assertEqual(self.livro.copias_disponiveis, 2)

    def test_devolucao_sem_emprestimo(self):
        with self.assertRaises(ValueError):
            self.biblioteca.registrar_devolucao(
                1, "U001", self.data
            )

    def test_devolucao_duplicada(self):
        self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        self.biblioteca.registrar_devolucao(
            1, "U001", self.data
        )

        with self.assertRaises(ValueError):
            self.biblioteca.registrar_devolucao(
                1, "U001", self.data
            )

        self.assertEqual(self.livro.copias_disponiveis, 2)

    def test_devolucao_data_invalida(self):
        emprestimo = self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        with self.assertRaises(ValueError):
            self.biblioteca.registrar_devolucao(
                1, "U001", date(2026, 11, 29)
            )

        self.assertTrue(emprestimo.ativo)
        self.assertEqual(self.livro.copias_disponiveis, 1)

    # TESTES DE CONSULTA

    def test_consulta_titulo(self):
        resultado = self.biblioteca.consultar_por_titulo(
            "casmurro"
        )
        self.assertEqual(resultado, [self.livro])

    def test_consulta_autor(self):
        resultado = self.biblioteca.consultar_por_autor(
            "MACHADO"
        )
        self.assertEqual(resultado, [self.livro])

    def test_consulta_ano(self):
        resultado = self.biblioteca.consultar_por_ano(1899)
        self.assertEqual(resultado, [self.livro])

    def test_consulta_sem_resultado(self):
        resultado = self.biblioteca.consultar_por_titulo(
            "Livro inexistente"
        )
        self.assertEqual(resultado, [])

    def test_consultas_invalidas(self):
        with self.assertRaises(ValueError):
            self.biblioteca.consultar_por_titulo("")

        with self.assertRaises(ValueError):
            self.biblioteca.consultar_por_autor("")

        with self.assertRaises(ValueError):
            self.biblioteca.consultar_por_ano(0)

    # TESTES DE RELATÓRIOS E INDICADORES

    def test_livros_disponiveis(self):
        resultado = self.biblioteca.listar_livros_disponiveis()
        self.assertEqual(resultado, [self.livro])

    def test_livros_emprestados(self):
        self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        resultado = self.biblioteca.listar_livros_emprestados()
        self.assertEqual(resultado, [self.livro])

    def test_listagem_usuarios(self):
        resultado = self.biblioteca.listar_usuarios()
        self.assertEqual(resultado, [self.usuario])

    def test_emprestimos_ativos(self):
        emprestimo = self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        resultado = self.biblioteca.listar_emprestimos_ativos()
        self.assertEqual(resultado, [emprestimo])

    def test_indicadores(self):
        self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        esperado = {
            "total_livros": 1,
            "total_usuarios": 1,
            "total_copias": 2,
            "copias_disponiveis": 1,
            "copias_emprestadas": 1,
            "emprestimos_ativos": 1,
            "total_emprestimos": 1
        }

        self.assertEqual(
            self.biblioteca.gerar_indicadores(), esperado
        )


if __name__ == "__main__":
    unittest.main()
