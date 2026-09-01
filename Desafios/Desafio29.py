valor = int(input("Digite um numero para ser calculado em sequencia: "))
print("-"*100)

soma = ""
resultado = 0
for i in range(1,valor+1):
    resultado = resultado + i
    soma += f"{i}"
    if i < valor:
        soma += " + " 
print(f"{soma} = {resultado}")
print(f"Resultado da soma = {resultado}")