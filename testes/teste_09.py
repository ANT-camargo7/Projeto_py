print("-"*30)
for i in range(5):
    print("REPETIÇÃO")
print("Fim da repetição")
print("-"*30)

for i in range(5):
    print(f"{i}")
print("Fim da repetição")
print("-"*30)

for i in range(1,6):
    print(f"{i}")
print("Fim da repetição")
print("-"*30)

#O 1ºnumero é onde começa. O 2º é onde termina -1. O 3º é de quantos em quantos numeros vai a sequencia
for i in range(1,26,5):
    print(f"{i}")
print("Fim da repetição")
print("-"*30)

#outros tipos de repetição
lista = ["A","B","C","D"]
for item in lista:
    print(lista)

print("-"*100)

for item in ["A","B","C","D"]:
    print(item)

print("-"*100)

palavra = "Granola" 
for letra in palavra:
    print(letra)