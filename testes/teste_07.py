numero = int(input("Digite um numero: "))

#IF composto (AND OR )

#OR
if numero == 6 or numero == 9:
    print("Você digitou um dos numeros magicos!!!!!")
else:
    print("Que pena você não digitou um dos numeros magicos.")

#AND
if numero >0 and numero <10:
    print("Você digitou um numero maior que 0 e menor que 10.")
else:
    print("Você não digitou um numero maior que 0 e menor que 10.")

#IF ENCADEADO --> trabalhando com mutiplas perguntas.
if numero == 5:
    print("você digitou o numero 5.")
elif numero == 7:
    print("você digitou o numero 7.")
elif numero == 0:
    print("você digitou o numero 0.")
else:
    print("Você não digitou o numero 5 , 7 e nem o 0.")