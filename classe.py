class Produto:

    def __init__(self, nome, preco, quantidade , categoria , data_cadastro):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.categoria = categoria
        self.data_cadastro = data_cadastro

    def __str__(self):
        return f"Produto: {self.nome}, Preço: {self.preco}, Quantidade: {self.quantidade}, Categoria: {self.categoria}, Data de Cadastro: {self.data_cadastro}"

    def to_dict(self):
        """Converte o Produto em dicionário para poder salvar no JSON.

        A categoria é um objeto, então guardamos só o nome dela (um texto).
        """
        return {
            "nome": self.nome,
            "preco": self.preco,
            "quantidade": self.quantidade,
            "categoria": self.categoria.nome,
            "data_cadastro": self.data_cadastro,
        }

    @classmethod
    def from_dict(cls, dados):
        """Recria um Produto a partir de um dicionário lido do JSON."""
        return cls(
            dados["nome"],
            dados["preco"],
            dados["quantidade"],
            cls.Categoria(dados["categoria"]),
            dados["data_cadastro"],
        )

    class Categoria:

        def __init__(self, nome):
            self.nome = nome

        def __str__(self):
            return f"Categoria: {self.nome}"

    