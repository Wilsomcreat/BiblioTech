
# Projeto BiblioTech
# Módulo: teste_emprestimo.py
# Descrição: Testes automatizados da classe Emprestimo.

import unittest
from datetime import date
from modelos.emprestimo import Emprestimo


class TesteEmprestimo(unittest.TestCase):
    """Testa os atributos, métodos e validações dos empréstimos."""

    def setUp(self):
        """Prepara um empréstimo válido antes de cada teste."""

        self.emprestimo = Emprestimo(
            1,
            "U001",
            date(2026, 11, 30)
        )

    def test_criacao_emprestimo(self):
        """Verifica os atributos iniciais do empréstimo."""

        self.assertEqual(
            self.emprestimo.identificador_livro, 1
        )
        self.assertEqual(
            self.emprestimo.identificacao_usuario, "U001"
        )
        self.assertEqual(
            self.emprestimo.data_emprestimo, date(2026, 11, 30)
        )
        self.assertIsNone(self.emprestimo.data_devolucao)
        self.assertTrue(self.emprestimo.ativo)

    def test_identificador_livro_invalido(self):
        """Verifica a rejeição de identificadores inválidos."""

        for valor in (0, -1, "", "L001", None, True, 1.5):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    Emprestimo(valor, "U001", date(2026, 11, 30))

    def test_identificacao_usuario_invalida(self):
        """Verifica a rejeição de identificações inválidas."""

        for valor in ("", "   ", 123, None):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    Emprestimo(1, valor, date(2026, 11, 30))

    def test_data_emprestimo_invalida(self):
        """Verifica a rejeição de uma data de tipo inválido."""

        with self.assertRaises(ValueError):
            Emprestimo(1, "U001", "30/11/2026")

    def test_registrar_devolucao(self):
        """Verifica o registro e o encerramento do empréstimo."""

        data_devolucao = date(2026, 12, 5)
        self.emprestimo.registrar_devolucao(data_devolucao)

        self.assertEqual(
            self.emprestimo.data_devolucao, data_devolucao
        )
        self.assertFalse(self.emprestimo.ativo)

    def test_devolucao_duplicada(self):
        """Verifica o bloqueio de devoluções duplicadas."""

        self.emprestimo.registrar_devolucao(date(2026, 12, 5))

        with self.assertRaises(ValueError):
            self.emprestimo.registrar_devolucao(date(2026, 12, 6))

    def test_data_devolucao_invalida(self):
        """Verifica a rejeição de uma data de devolução inválida."""

        with self.assertRaises(ValueError):
            self.emprestimo.registrar_devolucao("05/12/2026")

        self.assertTrue(self.emprestimo.ativo)
        self.assertIsNone(self.emprestimo.data_devolucao)

    def test_devolucao_anterior_ao_emprestimo(self):
        """Impede devoluções anteriores à data do empréstimo."""

        with self.assertRaises(ValueError):
            self.emprestimo.registrar_devolucao(date(2026, 11, 29))

        self.assertTrue(self.emprestimo.ativo)
        self.assertIsNone(self.emprestimo.data_devolucao)

    def test_remocao_espacos(self):
        """Verifica a remoção de espaços na identificação do usuário."""

        emprestimo = Emprestimo(
            1, " U001 ", date(2026, 11, 30)
        )

        self.assertEqual(emprestimo.identificador_livro, 1)
        self.assertEqual(emprestimo.identificacao_usuario, "U001")

    def test_dicionario_emprestimo_ativo(self):
        """Verifica a conversão de um empréstimo ativo."""

        esperado = {
            "identificador_livro": 1,
            "identificacao_usuario": "U001",
            "data_emprestimo": "2026-11-30",
            "data_devolucao": None,
            "ativo": True
        }

        self.assertEqual(
            self.emprestimo.para_dicionario(), esperado
        )

    def test_dicionario_emprestimo_encerrado(self):
        """Verifica a conversão de um empréstimo encerrado."""

        self.emprestimo.registrar_devolucao(date(2026, 12, 5))

        esperado = {
            "identificador_livro": 1,
            "identificacao_usuario": "U001",
            "data_emprestimo": "2026-11-30",
            "data_devolucao": "2026-12-05",
            "ativo": False
        }

        self.assertEqual(
            self.emprestimo.para_dicionario(), esperado
        )


if __name__ == "__main__":
    unittest.main()
