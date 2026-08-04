lista = ["a","b","c","d","e"]
lista2 = ["abc","123","1.23","True","2**6"] 

print(lista)
print(lista[0])
print(f"Item #4: {lista[3]}")

lista[2] = "mudou o valor"
print(lista)
valor1 = "a"
valor2 = "g" 

if valor1 in lista:
    print(f"{valor1} esta na lista.")
if valor2 not in lista:
    print(f"{valor2} NÃO esta na lista.")