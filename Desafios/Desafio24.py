n1 = int(input("Digite um numero: "))
n2 = int(input("Digite outro numero: "))

operador = input("Digite o operador que você quer aplicar nos numeros mencionados: ")

operadores = ["+","//","%","**","-","*","/"]
 

if operador in operadores:

    if n2 == 0 and operador in ["/","//","%"]:
         print("ERRO! Não se pode dividir um numero por 0.")
         resultado = "ERRO!"
    if operador == "+":
        resultado = n1 + n2
    elif operador == "-":
        resultado = n1 - n2
    elif operador == "**":
        resultado = n1 ** n2
    elif operador == "//":
        resultado= n1//n2
    elif operador == "%":
        resultado = n1%n2
    elif operador == "/":
            resultado = n1/n2
    elif operador == "*":
        resultado = n1*n2

    print(f"{n1} {operador} {n2} = {resultado}.")
else:
    print("Operador inexistente.")