
# BiblioTech

Sistema Integrado de Gestão de Biblioteca.

## Sobre o projeto

Projeto acadêmico desenvolvido para a disciplina de
Projeto Integrado de Arquitetura de Dados do curso
de Ciência de Dados.

O sistema foi desenvolvido em Python, utilizando
programação orientada a objetos, arquitetura modular
e armazenamento permanente em arquivos JSON.

## Funcionalidades

- Cadastro de livros.
- Cadastro de usuários.
- Controle de empréstimos e devoluções.
- Consultas por título, autor e ano de publicação.
- Geração de relatórios.
- Indicadores dinâmicos.
- Armazenamento permanente dos dados.
- Tratamento de erros e exceções.
- Geração de uma base de demonstração.

## Tecnologias utilizadas

- Python 3.14.7
- Rich 15.0.0
- JSON
- Unittest
- Visual Studio Code
- Git e GitHub

## Estrutura do projeto

- modelos/: Classes de representação dos dados.
- testes/: Testes automatizados.
- biblioteca.py: Regras de negócio.
- armazenamento.py: Persistência dos dados.
- interface.py: Interface visual.
- main.py: Inicialização do sistema.
- popular_dados.py: Base de demonstração.
- requirements.txt: Dependências do projeto.

## Instalação

Execute os comandos no terminal, na raiz do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Base de demonstração

Para gerar os dados fictícios:

```powershell
.\.venv\Scripts\python.exe popular_dados.py
```

A base de demonstração permite avaliar o sistema
com livros, usuários e registros de empréstimos.

## Execução do sistema

```powershell
.\.venv\Scripts\python.exe main.py
```

## Testes automatizados

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s testes -p "teste_*.py" -v
```

Na validação final do desenvolvimento, foram
executados 64 testes automatizados, todos aprovados,
sem falhas ou erros.

## Finalidade acadêmica

Projeto desenvolvido para aplicação prática dos
conhecimentos adquiridos durante a graduação em
Ciência de Dados.

## Ano de desenvolvimento

2026.
