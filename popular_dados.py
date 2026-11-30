"""
Projeto: BiblioTech
Disciplina: Projeto Integrado - Arquitetura de Dados
Módulo: popular_dados.py
Descrição: Geração de uma base demonstrativa com títulos reais,
usuários fictícios e movimentações simuladas.
Ano: 2026
"""

from datetime import date, timedelta, datetime
from shutil import copy2

from armazenamento import ARQUIVO_DADOS, carregar_dados, salvar_dados
from modelos.livro import Livro
from modelos.usuario import Usuario


# Catálogo de demonstração: título, autor e ano de publicação
# de referência (obra original ou edição de referência).
CATALOGO = [
    ("Dom Casmurro", "Machado de Assis", 1899),
    ("Memórias Póstumas de Brás Cubas", "Machado de Assis", 1881),
    ("Quincas Borba", "Machado de Assis", 1891),
    ("O Alienista", "Machado de Assis", 1882),
    ("Esaú e Jacó", "Machado de Assis", 1904),
    ("Iracema", "José de Alencar", 1865),
    ("O Guarani", "José de Alencar", 1857),
    ("Senhora", "José de Alencar", 1875),
    ("O Cortiço", "Aluísio Azevedo", 1890),
    ("O Mulato", "Aluísio Azevedo", 1881),
    ("Triste Fim de Policarpo Quaresma", "Lima Barreto", 1915),
    ("Clara dos Anjos", "Lima Barreto", 1948),
    ("Macunaíma", "Mário de Andrade", 1928),
    ("Vidas Secas", "Graciliano Ramos", 1938),
    ("São Bernardo", "Graciliano Ramos", 1934),
    ("Capitães da Areia", "Jorge Amado", 1937),
    ("Gabriela, Cravo e Canela", "Jorge Amado", 1958),
    ("Grande Sertão: Veredas", "João Guimarães Rosa", 1956),
    ("A Hora da Estrela", "Clarice Lispector", 1977),
    ("Perto do Coração Selvagem", "Clarice Lispector", 1943),
    ("O Quinze", "Rachel de Queiroz", 1930),
    ("Quarto de Despejo", "Carolina Maria de Jesus", 1960),
    ("A Escrava Isaura", "Bernardo Guimarães", 1875),
    ("A Moreninha", "Joaquim Manuel de Macedo", 1844),
    ("1984", "George Orwell", 1949),
    ("A Revolução dos Bichos", "George Orwell", 1945),
    ("Orgulho e Preconceito", "Jane Austen", 1813),
    ("Razão e Sensibilidade", "Jane Austen", 1811),
    ("Jane Eyre", "Charlotte Brontë", 1847),
    ("O Morro dos Ventos Uivantes", "Emily Brontë", 1847),
    ("Frankenstein", "Mary Shelley", 1818),
    ("Drácula", "Bram Stoker", 1897),
    ("Os Miseráveis", "Victor Hugo", 1862),
    ("O Conde de Monte Cristo", "Alexandre Dumas", 1844),
    ("Crime e Castigo", "Fiódor Dostoiévski", 1866),
    ("Guerra e Paz", "Liev Tolstói", 1869),
    ("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943),
    ("O Hobbit", "J. R. R. Tolkien", 1937),
    ("O Velho e o Mar", "Ernest Hemingway", 1952),
    ("O Processo", "Franz Kafka", 1925),
    ("A Origem das Espécies", "Charles Darwin", 1859),
    ("Uma Breve História do Tempo", "Stephen Hawking", 1988),
    ("Cosmos", "Carl Sagan", 1980),
    ("O Gene Egoísta", "Richard Dawkins", 1976),
    ("O Mundo Assombrado pelos Demônios", "Carl Sagan", 1995),
    ("O Príncipe", "Nicolau Maquiavel", 1532),
    ("A Riqueza das Nações", "Adam Smith", 1776),
    ("Código Limpo", "Robert C. Martin", 2008),
    ("O Programador Pragmático", "Andrew Hunt e David Thomas", 1999),
    ("Python Fluente", "Luciano Ramalho", 2015),
]


def popular_dados() -> None:
    """Completa a base sem excluir registros existentes."""
    biblioteca = carregar_dados()
    antes = biblioteca.gerar_indicadores()
    encerrados_antes = sum(not e.ativo for e in biblioteca.emprestimos)

    # Evita repetir títulos e autores já cadastrados.
    catalogados = {
        (l.titulo.strip().casefold(), l.autor.strip().casefold())
        for l in biblioteca.livros.values()
    }
    proximo_id = max(biblioteca.livros, default=0) + 1

    for titulo, autor, ano in CATALOGO:
        if len(biblioteca.livros) >= 50:
            break
        chave = (titulo.casefold(), autor.casefold())
        if chave in catalogados:
            continue
        quantidade = 2 + proximo_id % 7
        biblioteca.cadastrar_livro(
            Livro(proximo_id, titulo, autor, ano, quantidade)
        )
        catalogados.add(chave)
        proximo_id += 1

    # Identificações e endereços de contato exclusivamente fictícios.
    numero = 1
    while len(biblioteca.usuarios) < 20:
        identificacao = f"DEMO{numero:03d}"
        if identificacao not in biblioteca.usuarios:
            biblioteca.cadastrar_usuario(Usuario(
                f"Leitor Demonstração {numero:02d}",
                identificacao,
                f"leitor{numero:03d}@example.com"
            ))
        numero += 1

    # Usa somente usuários e livros cadastrados e evita repetir pares.
    # Prefere contas demonstrativas, sem utilizar a conta pessoal existente.
    usuarios = [u for u in biblioteca.usuarios if u.startswith("DEMO")]
    if not usuarios:
        usuarios = list(biblioteca.usuarios)
    livros = list(biblioteca.livros.values())
    pares_usados = {
        (e.identificador_livro, e.identificacao_usuario)
        for e in biblioteca.emprestimos
    }
    hoje = date.today()

    def criar_movimentacoes(quantidade: int, encerrar: bool) -> None:
        """Cria registros válidos por meio das regras de negócio."""
        criados = 0
        for rodada in range(len(usuarios)):
            for indice, livro in enumerate(livros):
                if criados >= quantidade:
                    return
                usuario = usuarios[(indice + rodada) % len(usuarios)]
                par = (livro.id_livro, usuario)
                if par in pares_usados or not livro.verificar_disponibilidade():
                    continue
                if encerrar:
                    biblioteca.registrar_emprestimo(
                        livro.id_livro, usuario, hoje - timedelta(days=14)
                    )
                    biblioteca.registrar_devolucao(
                        livro.id_livro, usuario, hoje - timedelta(days=7)
                    )
                else:
                    biblioteca.registrar_emprestimo(
                        livro.id_livro, usuario, hoje - timedelta(days=indice % 5)
                    )
                pares_usados.add(par)
                criados += 1
        if criados < quantidade:
            raise ValueError("Não há pares ou exemplares suficientes para completar a demonstração.")

    criar_movimentacoes(max(0, 10 - encerrados_antes), True)
    criar_movimentacoes(max(0, 15 - antes["emprestimos_ativos"]), False)

    depois = biblioteca.gerar_indicadores()
    encerrados = sum(not e.ativo for e in biblioteca.emprestimos)

    # Preserva a versão anterior do JSON antes de gravar novos dados.
    if depois != antes:
        if ARQUIVO_DADOS.exists():
            carimbo = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            backup = ARQUIVO_DADOS.with_name(f"biblioteca_backup_{carimbo}.json")
            copy2(ARQUIVO_DADOS, backup)
            print(f"Backup criado: {backup.name}")
        salvar_dados(biblioteca)
        print("Base de demonstração salva com sucesso.")
    else:
        print("Base já preenchida. Nenhuma alteração necessária.")

    # Confirma a leitura dos dados efetivamente gravados.
    confirmacao = carregar_dados().gerar_indicadores()
    if confirmacao != depois:
        raise ValueError("Os indicadores recuperados não correspondem aos dados gravados.")

    print("\nBIBLIOTECH - BASE DE DEMONSTRAÇÃO")
    print(f"Livros cadastrados: {depois['total_livros']}")
    print(f"Usuários cadastrados: {depois['total_usuarios']}")
    print(f"Total de exemplares: {depois['total_copias']}")
    print(f"Exemplares disponíveis: {depois['copias_disponiveis']}")
    print(f"Empréstimos ativos: {depois['emprestimos_ativos']}")
    print(f"Empréstimos encerrados: {encerrados}")
    print(f"Total de empréstimos: {depois['total_emprestimos']}")


if __name__ == "__main__":
    try:
        popular_dados()
    except (ValueError, OSError) as erro:
        raise SystemExit(f"Não foi possível popular a base: {erro}") from erro
