dinheiro = float(input("Digite quanto dinheiro você tem em sua conta bancaria (em R$): "))

litros = int(input("Digite quantos litros você encheu no tanque de gasolina do seu carro: "))

valorLitro = float(input("Digite qual o preço (em R$) do litro da gasolina: "))

preço = valorLitro * litros

print(f"O preço da sua conta sera de {preço} R$.")

if preço > dinheiro:
    print("Você não tem o dinheiro suficiente para pagar a gasolina")
else:
    print("Você tem o dinheiro suficiente para pagar a gasolina. O pagamento sera realizado com sucesso.")