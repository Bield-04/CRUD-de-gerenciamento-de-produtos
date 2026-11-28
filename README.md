# CRUD de Mercado

Meu primeiro projeto em Python: um sistema simples de cadastro de produtos no terminal, com operações de **CRUD** (Create, Read, Update, Delete) e persistência dos dados em arquivo JSON.

## Funcionalidades

- **Cadastrar produto**: informa nome, preço, quantidade, categoria e data de cadastro.
- **Listar produtos**: exibe todos os produtos cadastrados.
- **Atualizar produto**: busca um produto pelo nome e permite alterar seus dados.
- **Excluir produto**: remove um produto da lista pelo nome.
- **Salvar automaticamente**: as alterações são gravadas em `produtos.json`.

## Estrutura do projeto

```text
CRUD-de-mercado/
├── classe.py        # Classe Produto, Categoria e conversão para/de dicionário
├── main.py          # Menu, funções CRUD e leitura/escrita do JSON
├── produtos.json    # Dados salvos dos produtos
└── README.md        # Documentação do projeto
```

## Tecnologias utilizadas

- **Python 3**
- Bibliotecas padrão:
  - `json` — leitura e escrita dos dados
  - `pathlib` — resolução do caminho do arquivo JSON

> Não é necessário instalar dependências externas.

## Como executar

1. Certifique-se de ter o Python 3 instalado.
2. Abra o terminal na pasta do projeto.
3. Execute:

```bash
python main.py
```

No Windows, dependendo da instalação, pode ser necessário usar:

```bash
python3 main.py
```

## Como usar

Ao iniciar o programa, será exibido um menu:

```text
1 - Cadastrar produto
2 - Listar produtos
3 - Atualizar produto
4 - Excluir produto
5 - Sair
```

Digite o número da opção desejada e siga as instruções no terminal.

### Exemplo de cadastro

```text
Digite o nome do produto: Arroz
Digite o preço do produto: 25,90
Digite a quantidade do produto: 10
Digite a categoria do produto: Alimentos
Digite a data de cadastro do produto (dd/mm/aaaa): 28/11/2026
```

## Formato dos dados (`produtos.json`)

Os produtos são salvos em uma lista JSON. Exemplo:

```json
[
  {
    "nome": "Xbox Series X",
    "preco": 3000.0,
    "quantidade": 30,
    "categoria": "Entreterimento",
    "data_cadastro": "26/11/2026"
  }
]
```

Campos de cada produto:

| Campo | Tipo | Descrição |
|---|---|---|
| `nome` | string | Nome do produto |
| `preco` | número | Preço do produto |
| `quantidade` | inteiro | Quantidade em estoque/cadastro |
| `categoria` | string | Nome da categoria |
| `data_cadastro` | string | Data no formato `dd/mm/aaaa` |

## Organização do código

### `classe.py`

- **`Produto`**: representa um produto com nome, preço, quantidade, categoria e data de cadastro.
- **`Produto.to_dict()`**: converte o objeto para dicionário, facilitando salvar no JSON.
- **`Produto.from_dict()`**: recria um objeto `Produto` a partir de dados lidos do JSON.
- **`Produto.Categoria`**: classe interna usada para representar a categoria do produto.

### `main.py`

- **`carregar_produtos()`**: lê o arquivo `produtos.json` e retorna uma lista de objetos `Produto`.
- **`salvar_produtos(produtos)`**: grava a lista de produtos no JSON.
- **`cadastrar_produto()`**: coleta os dados pelo terminal e cria um novo produto.
- **`listar_produtos(produtos)`**: mostra os produtos cadastrados.
- **`atualizar_produto(produtos)`**: atualiza os dados de um produto existente.
- **`excluir_produto(produtos)`**: remove um produto existente.
- **Loop principal**: exibe o menu e executa a opção escolhida pelo usuário.

## Observações e possíveis melhorias

Este projeto cumpre bem o objetivo de praticar lógica, classes, funções, listas, entrada/saída no terminal e persistência em JSON. Algumas melhorias futuras possíveis:

- Validar entradas (por exemplo, evitar preço/quantidade inválidos ou campos vazios).
- Tratar casos de produtos com nomes duplicados.
- Permitir buscar produtos por parte do nome ou por categoria.
- Separar melhor a interface de terminal da lógica de negócio.
- Adicionar testes automatizados.
- Criar uma interface gráfica ou API no futuro.

## Autor

Projeto desenvolvido por Bield_04 como primeiro projeto prático de CRUD em Python.
