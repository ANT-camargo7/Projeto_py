cardapio = ["Lasanha","Macarrão","Arroz com Feijão","Sorvete da clara","Picanha","Sorvete Napolitano sem morango","Henrique"]

print("-- (Cardapio) --")
for prato in cardapio:
    print(f">> {prato}")

print("-"*100)

escolha = input("Escolha um dos pratos do cardapio: ")

print("-"*100)

if escolha in cardapio:
   print("O seu prato chegara na sua mesa em alguns minutos.")
else:
    print("Infelizmente o prato que você pediu não esta no cardapio. Reinicie o programa e pessa outra coisa.")