
# Projeto BiblioTech
# Módulo: armazenamento.py
# Descrição: Persistência e recuperação dos dados em formato JSON.

import json
from pathlib import Path
from datetime import date

from biblioteca import Biblioteca
from modelos.livro import Livro
from modelos.usuario import Usuario
from modelos.emprestimo import Emprestimo


# Define o caminho padrão do arquivo de armazenamento.
ARQUIVO_DADOS = (
    Path(__file__).resolve().parent / "dados" / "biblioteca.json"
)


def salvar_dados(
    biblioteca: Biblioteca,
    caminho: Path = ARQUIVO_DADOS
) -> None:
    """Salva os dados da biblioteca em um arquivo JSON."""

    caminho = Path(caminho)

    # Organiza os registros em uma estrutura de dicionário.
    dados = {
        "livros": [
            livro.to_dict()
            for livro in biblioteca.livros.values()
        ],
        "usuarios": [
            usuario.para_dicionario()
            for usuario in biblioteca.usuarios.values()
        ],
        "emprestimos": [
            emprestimo.para_dicionario()
            for emprestimo in biblioteca.emprestimos
        ]
    }

    # Cria a pasta de armazenamento, caso não exista.
    caminho.parent.mkdir(parents=True, exist_ok=True)

    # Utiliza um arquivo temporário para proteger os dados.
    temporario = caminho.with_suffix(".tmp")

    try:
        with temporario.open("w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        # Substitui o arquivo somente após a gravação.
        temporario.replace(caminho)

    finally:
        # Remove arquivos temporários remanescentes.
        if temporario.exists():
            temporario.unlink()


def carregar_dados(
    caminho: Path = ARQUIVO_DADOS
) -> Biblioteca:
    """Recupera os dados armazenados e reconstrói os objetos."""

    caminho = Path(caminho)
    biblioteca = Biblioteca()

    # Retorna uma biblioteca vazia na primeira execução.
    if not caminho.exists():
        return biblioteca

    try:
        with caminho.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        # Reconstrói os objetos da classe Livro.
        for registro in dados["livros"]:
            livro = Livro(
                registro["id_livro"],
                registro["titulo"],
                registro["autor"],
                registro["ano_publicacao"],
                registro["copias_totais"]
            )

            disponiveis = registro["copias_disponiveis"]

            # Verifica a consistência da quantidade armazenada.
            if (
                type(disponiveis) is not int
                or not 0 <= disponiveis <= livro.copias_totais
            ):
                raise ValueError("Estoque armazenado inválido.")

            livro.copias_disponiveis = disponiveis
            biblioteca.cadastrar_livro(livro)

        # Reconstrói os objetos da classe Usuario.
        for registro in dados["usuarios"]:
            usuario = Usuario(
                registro["nome"],
                registro["identificacao"],
                registro["contato"]
            )

            biblioteca.cadastrar_usuario(usuario)

        # Reconstrói os registros de empréstimos.
        for registro in dados["emprestimos"]:
            emprestimo = Emprestimo(
                registro["identificador_livro"],
                registro["identificacao_usuario"],
                date.fromisoformat(registro["data_emprestimo"])
            )

            # Verifica os vínculos com os cadastros.
            if emprestimo.identificador_livro not in biblioteca.livros:
                raise ValueError("Livro do empréstimo não encontrado.")

            if emprestimo.identificacao_usuario not in biblioteca.usuarios:
                raise ValueError("Usuário do empréstimo não encontrado.")

            # Restaura os empréstimos já encerrados.
            if registro["data_devolucao"] is not None:
                emprestimo.registrar_devolucao(
                    date.fromisoformat(registro["data_devolucao"])
                )

            if registro["ativo"] is not emprestimo.ativo:
                raise ValueError("Situação do empréstimo inconsistente.")

            biblioteca.emprestimos.append(emprestimo)

        # Confere a relação entre estoque e empréstimos ativos.
        for livro in biblioteca.livros.values():
            quantidade_emprestada = sum(
                1 for emprestimo in biblioteca.emprestimos
                if emprestimo.identificador_livro == livro.id_livro
                and emprestimo.ativo
            )

            if quantidade_emprestada != (
                livro.copias_totais - livro.copias_disponiveis
            ):
                raise ValueError("Inconsistência nos dados do estoque.")

    except (ValueError, KeyError, TypeError, AttributeError) as erro:
        raise ValueError(
            "Não foi possível recuperar os dados da biblioteca."
        ) from erro

    return biblioteca
