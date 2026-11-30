# Projeto BiblioTech
# Módulo: teste_armazenamento.py
# Descrição: Testes do armazenamento permanente em JSON.

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import date

from armazenamento import salvar_dados, carregar_dados
from biblioteca import Biblioteca
from modelos.livro import Livro
from modelos.usuario import Usuario


class TesteArmazenamento(unittest.TestCase):
    """Valida o salvamento e a recuperação dos dados."""

    def setUp(self):
        """Prepara uma biblioteca de teste."""

        self.biblioteca = Biblioteca()

        self.livro = Livro(
            1,
            "Dom Casmurro",
            "Machado de Assis",
            1899,
            2
        )

        self.usuario = Usuario(
            "Maria Silva",
            "U001",
            "maria@example.com"
        )

        self.biblioteca.cadastrar_livro(self.livro)
        self.biblioteca.cadastrar_usuario(self.usuario)

        self.data = date(2026, 11, 30)

    def test_salvar_e_carregar_biblioteca_vazia(self):
        """Verifica o salvamento e a leitura de uma biblioteca vazia."""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"

            salvar_dados(Biblioteca(), caminho)
            biblioteca_carregada = carregar_dados(caminho)

            self.assertEqual(len(biblioteca_carregada.livros), 0)
            self.assertEqual(len(biblioteca_carregada.usuarios), 0)
            self.assertEqual(len(biblioteca_carregada.emprestimos), 0)

    def test_salvar_e_carregar_dados(self):
        """Verifica a persistência completa dos dados."""

        self.biblioteca.registrar_emprestimo(
            1, "U001", self.data
        )

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"

            salvar_dados(self.biblioteca, caminho)
            biblioteca_carregada = carregar_dados(caminho)

            self.assertEqual(len(biblioteca_carregada.livros), 1)
            self.assertEqual(len(biblioteca_carregada.usuarios), 1)
            self.assertEqual(len(biblioteca_carregada.emprestimos), 1)

            livro = biblioteca_carregada.livros[1]
            self.assertEqual(livro.titulo, "Dom Casmurro")
            self.assertEqual(livro.copias_totais, 2)
            self.assertEqual(livro.copias_disponiveis, 1)

            usuario = biblioteca_carregada.usuarios["U001"]
            self.assertEqual(usuario.nome, "Maria Silva")
            self.assertEqual(usuario.contato, "maria@example.com")

            emprestimo = biblioteca_carregada.emprestimos[0]
            self.assertEqual(emprestimo.identificador_livro, 1)
            self.assertEqual(emprestimo.identificacao_usuario, "U001")
            self.assertEqual(emprestimo.data_emprestimo, self.data)
            self.assertTrue(emprestimo.ativo)

    def test_carregar_arquivo_inexistente(self):
        """Retorna uma biblioteca vazia quando o arquivo não existe."""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "inexistente.json"
            biblioteca_carregada = carregar_dados(caminho)

            self.assertEqual(len(biblioteca_carregada.livros), 0)
            self.assertEqual(len(biblioteca_carregada.usuarios), 0)
            self.assertEqual(len(biblioteca_carregada.emprestimos), 0)

    def test_carregar_estoque_invalido(self):
        """Impede o carregamento de estoque inconsistente."""

        conteudo = """
{
    "livros": [
        {
            "id_livro": 1,
            "titulo": "Dom Casmurro",
            "autor": "Machado de Assis",
            "ano_publicacao": 1899,
            "copias_totais": 2,
            "copias_disponiveis": 5
        }
    ],
    "usuarios": [],
    "emprestimos": []
}
"""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"
            caminho.write_text(conteudo, encoding="utf-8")

            with self.assertRaises(ValueError):
                carregar_dados(caminho)

    def test_carregar_emprestimo_com_livro_inexistente(self):
        """Impede empréstimos vinculados a livros ausentes."""

        conteudo = """
{
    "livros": [],
    "usuarios": [
        {
            "nome": "Maria Silva",
            "identificacao": "U001",
            "contato": "maria@example.com"
        }
    ],
    "emprestimos": [
        {
            "identificador_livro": 1,
            "identificacao_usuario": "U001",
            "data_emprestimo": "2026-11-30",
            "data_devolucao": null,
            "ativo": true
        }
    ]
}
"""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"
            caminho.write_text(conteudo, encoding="utf-8")

            with self.assertRaises(ValueError):
                carregar_dados(caminho)

    def test_carregar_emprestimo_com_usuario_inexistente(self):
        """Impede empréstimos vinculados a usuários ausentes."""

        conteudo = """
{
    "livros": [
        {
            "id_livro": 1,
            "titulo": "Dom Casmurro",
            "autor": "Machado de Assis",
            "ano_publicacao": 1899,
            "copias_totais": 2,
            "copias_disponiveis": 2
        }
    ],
    "usuarios": [],
    "emprestimos": [
        {
            "identificador_livro": 1,
            "identificacao_usuario": "U001",
            "data_emprestimo": "2026-11-30",
            "data_devolucao": null,
            "ativo": true
        }
    ]
}
"""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"
            caminho.write_text(conteudo, encoding="utf-8")

            with self.assertRaises(ValueError):
                carregar_dados(caminho)

    def test_carregar_situacao_inconsistente(self):
        """Impede inconsistência entre ativo e data de devolução."""

        conteudo = """
{
    "livros": [
        {
            "id_livro": 1,
            "titulo": "Dom Casmurro",
            "autor": "Machado de Assis",
            "ano_publicacao": 1899,
            "copias_totais": 2,
            "copias_disponiveis": 2
        }
    ],
    "usuarios": [
        {
            "nome": "Maria Silva",
            "identificacao": "U001",
            "contato": "maria@example.com"
        }
    ],
    "emprestimos": [
        {
            "identificador_livro": 1,
            "identificacao_usuario": "U001",
            "data_emprestimo": "2026-11-30",
            "data_devolucao": "2026-12-01",
            "ativo": true
        }
    ]
}
"""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"
            caminho.write_text(conteudo, encoding="utf-8")

            with self.assertRaises(ValueError):
                carregar_dados(caminho)

    def test_carregar_arquivo_json_invalido(self):
        """Impede o carregamento de conteúdo JSON inválido."""

        with TemporaryDirectory() as pasta_temporaria:
            caminho = Path(pasta_temporaria) / "biblioteca.json"
            caminho.write_text("{ arquivo invalido ", encoding="utf-8")

            with self.assertRaises(ValueError):
                carregar_dados(caminho)


if __name__ == "__main__":
    unittest.main()