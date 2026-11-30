"""
Projeto: BiblioTech
Disciplina: Projeto Integrado - Arquitetura de Dados
Módulo: main.py
Descrição: Inicialização, navegação e persistência do sistema.
Versão: 1.0
Ano: 2026
"""

from copy import deepcopy
from interface import (
    console, exibir_menu, cadastrar_livro, cadastrar_usuario,
    realizar_emprestimo, realizar_devolucao, consultar_acervo,
    gerar_relatorios
)
from armazenamento import carregar_dados, salvar_dados


def main() -> None:
    """Carrega os dados e mantém o menu em execução."""
    try:
        biblioteca = carregar_dados()
    except (OSError, ValueError) as erro:
        console.print(f"Erro ao carregar os dados: {erro}", style="red", markup=False)
        return

    # Relaciona as opções do menu às funções da interface.
    operacoes = {
        "01": cadastrar_livro,
        "02": cadastrar_usuario,
        "03": realizar_emprestimo,
        "04": realizar_devolucao,
        "05": consultar_acervo,
        "06": gerar_relatorios
    }
    alteracoes = {"01", "02", "03", "04"}

    try:
        while True:
            exibir_menu(biblioteca)
            opcao = console.input("\nEscolha uma opção: ").strip()
            # Aceita tanto 1 quanto 01, por exemplo.
            if opcao in "0123456" and len(opcao) == 1:
                opcao = opcao.zfill(2)
            if opcao == "00":
                console.print("Sistema encerrado.", style="green")
                break

            if opcao not in operacoes:
                console.print("Opção inválida.", style="red")
            else:
                try:
                    if opcao in alteracoes:
                        # Trabalha em uma cópia: só confirma a alteração
                        # em memória depois que o salvamento for concluído.
                        candidato = deepcopy(biblioteca)
                        operacoes[opcao](candidato)
                        salvar_dados(candidato)
                        biblioteca = candidato
                        console.print("Operação realizada e dados salvos.", style="green")
                    else:
                        operacoes[opcao](biblioteca)
                except (ValueError, OSError) as erro:
                    console.print(f"Operação não concluída: {erro}", style="red", markup=False)

            console.input("\nPressione Enter para voltar ao menu...")
    except (KeyboardInterrupt, EOFError):
        console.print("\nSistema encerrado.", style="yellow")


if __name__ == "__main__":
    main()
