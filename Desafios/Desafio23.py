cardapio = ["marmitex","abacate","caviar","bolo","strogonoff","bergamota","lasanha","feijão com farinha"]
preço = [20,9999,80,50,45,9,150,9999999,85]

print("ESSES SÃO OS NOSSOS PRATOS.")
print("----------------------------------------------------")
print(f"{cardapio}")
print("----------------------------------------------------")
pedido = int(input("Digite o indice do prato que você quer pedir: "))

if pedido in cardapio:
    print("O seu pedido esta no cardapio.")
    print(f"{cardapio[pedido]} - {preço[pedido]}")
    escolha = input("Você deseja continuar com o pedido(sim/não): ")
    if escolha == "sim":
        print("Pedido finalizado com sucesso.")
    else:
        print(f"Pedido de {cardapio[pedido]} foi cancelado.")
else:
    print("Você pediu algo que não esta no cardapio")


    