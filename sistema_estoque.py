"""codigo_produto = int(input())
nome_produto = str(input())
preco_produto = float(input())

estoque = {
    "codigo": codigo_produto,
    "nome": nome_produto,
    "preco": preco_produto,
}

codigo = estoque['codigo']
print(codigo) """


def cadastrar_produto(estoque):
    print("\n=== Cadastro de Produto ===")

    codigo = int(input("Código: "))

    # VERIFICA CÓDIGO DUPLICADO
    for produto in estoque:
        if produto["codigo"] == codigo:
            print("Erro: já existe um produto com esse código.")
            return

    nome = input("Nome: ")

    preco = float(input("Preço: "))
    if preco < 0:
        print("Erro: O preco não pode ser negativo.")
        return

    quantidade = int(input("Quantidade: "))
    if quantidade < 0:
        print("ERRO: QUANTIDADE INVALIDA")
        return

    produto = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    estoque.append(produto)
    print("Produto cadastrado com sucesso!")


def total_produtos(estoque):
    total = 0
    for produto in estoque:
        total += produto["quantidade"]

    print(f"\nTotal de itens em estoque: {total}")


def menu():
    estoque = []

    while True:
        print("\n==== MENU ====")
        print("1 - Cadastrar  Produto")
        print("2 - Calcular Total  de Produtos em Estoque ")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto(estoque)
        elif opcao == "2":
            total_produtos(estoque)
        elif opcao == "3":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida!")


menu()
