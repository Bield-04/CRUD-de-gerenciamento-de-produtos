from classe import Produto
import json
from pathlib import Path

# O JSON fica ao lado do main.py, não depende de onde você rodar o programa
CAMINHO_JSON = Path(__file__).with_name("produtos.json")


def carregar_produtos():
    """Lê o JSON e devolve uma lista de objetos Produto."""
    if not CAMINHO_JSON.exists():
        return []

    try:
        with open(CAMINHO_JSON, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)  # JSON -> lista de dicionários
        return [Produto.from_dict(item) for item in dados]  # dicionários -> Produto
    except (json.JSONDecodeError, OSError, KeyError):
        return []


def salvar_produtos(produtos):
    """Salva a lista de Produto no JSON (sobrescreve o arquivo inteiro)."""
    dados = [produto.to_dict() for produto in produtos]  # Produto -> dicionários
    with open(CAMINHO_JSON, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


def cadastrar_produto(): # CREATE

    nome = input("Digite o nome do produto: ") # Registrar o nome do produto
    preco = float(input("Digite o preço do produto: ").replace(",", ".")) # Aceita 12,50 ou 12.50
    quantidade = int(input("Digite a quantidade do produto: ")) # Registrar a quantidade do produto
    categoria_nome = input("Digite a categoria do produto: ") # Registrar a categoria do produto
    data_cadastro = input("Digite a data de cadastro do produto (dd/mm/aaaa): ") # Registrar a data de cadastro do produto

    categoria = Produto.Categoria(categoria_nome) # Criar uma instância da classe Categoria com o nome fornecido
    produto = Produto(nome, preco, quantidade, categoria, data_cadastro) # Criar uma instância da classe Produto com os dados fornecidos

    return produto

def listar_produtos(produtos): # READ

    if not produtos: # Se não houver produtos cadastrados
        print("Nenhum produto cadastrado.")
        return

    print("Produtos cadastrados:") # Exibir a lista de produtos cadastrados
    for produto in produtos: # Exibir os detalhes de cada produto
        print(produto)

def atualizar_produto(produtos): # UPDATE

    nome = input("Digite o nome do produto que deseja atualizar: ") # Solicitar o nome do produto que deseja atualizar

    for produto in produtos: # Percorrer a lista de produtos

        if produto.nome == nome: # Se o nome do produto corresponder ao nome fornecido, solicitar os novos dados do produto
            novo_nome = input("Digite o novo nome do produto: ")
            novo_preco = float(input("Digite o novo preço do produto: ").replace(",", "."))
            nova_quantidade = int(input("Digite a nova quantidade do produto: "))
            nova_categoria_nome = input("Digite a nova categoria do produto: ")
            nova_data_cadastro = input("Digite a nova data de cadastro do produto (dd/mm/aaaa): ")

            produto.nome = novo_nome
            produto.preco = novo_preco
            produto.quantidade = nova_quantidade
            produto.categoria = Produto.Categoria(nova_categoria_nome)
            produto.data_cadastro = nova_data_cadastro

            print("Produto atualizado com sucesso!")
            return

    print("Produto não encontrado.")


def excluir_produto(produtos): # DELETE

    nome = input("Digite o nome do produto que deseja excluir: ") # Solicitar o nome do produto que deseja excluir

    for produto in produtos: # Percorrer a lista de produtos

        if produto.nome == nome: # Se o nome do produto corresponder ao nome fornecido
            produtos.remove(produto)
            print("Produto excluído com sucesso!")
            return

    print("Produto não encontrado.")

print("Bem-vindo ao sistema de cadastro de produtos!") # Exibir mensagem de boas-vindas

print("Escolha uma opção:") # Exibir as opções disponíveis
print("1 - Cadastrar produto")
print("2 - Listar produtos")
print("3 - Atualizar produto")
print("4 - Excluir produto")
print("5 - Sair")

escolha = input("Digite o número da opção desejada: ") # Solicitar a escolha do usuário

produtos = carregar_produtos() # Carregar os produtos salvos no JSON (ou lista vazia)

while escolha != "5": # Enquanto a escolha do usuário não for "5" (sair)

    if escolha == "1": # Se a escolha for "1" (cadastrar produto)
        produto = cadastrar_produto() # Chamar a função para cadastrar o produto
        produtos.append(produto) # Adicionar o produto à lista de produtos
        salvar_produtos(produtos) # Salvar a alteração no JSON
        print("Produto cadastrado com sucesso!")

    elif escolha == "2": # Se a escolha for "2" (listar produtos)
        listar_produtos(produtos) # Chamar a função para listar os produtos

    elif escolha == "3": # Se a escolha for "3" (atualizar produto)
        atualizar_produto(produtos) # Chamar a função para atualizar o produto
        salvar_produtos(produtos) # Salvar a alteração no JSON

    elif escolha == "4": # Se a escolha for "4" (excluir produto)
        excluir_produto(produtos) # Chamar a função para excluir o produto
        salvar_produtos(produtos) # Salvar a alteração no JSON

    else: # Se a escolha não for válida
        print("Opção inválida. Tente novamente.")

    print("\nEscolha uma opção:") # Exibir as opções novamente
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar produto")
    print("4 - Excluir produto")
    print("5 - Sair")

    escolha = input("Digite o número da opção desejada: ") # Solicitar a nova escolha do usuário

print("Saindo do sistema. Até logo!") # Exibir mensagem de saída

