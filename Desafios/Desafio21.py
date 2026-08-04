sorvete = ["Baunilha", "Chocolate","Mista","Morango","pistache","flocos"]
print(sorvete)

coberturas = ["Caramelo","Chocolate", "Abacate","Raspa de parede"]
 
sorveteSabor = input("Escolha sabor do seu sorvete: ")

if sorveteSabor in sorvete:
    print(coberturas)
    coberturaSabor = input("Digite o sabor da sua cobertura: ")    
    pedido = sorveteSabor +" " + "com cobertura de " + coberturaSabor
    if coberturaSabor in coberturas:
        print(f"O seu sorvete sera de {pedido} ")
    else:
        print("Seu sorvete ficara sem cobertura. HA HA!!!")
else:
    print("Você ficara sem sorvete. HA HA!!!")