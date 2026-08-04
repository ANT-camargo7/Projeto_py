tanque = float(input("Digite quantos litros ainda cabem no seu tanque de gasolina: "))

gasolina = float(input("Digite quantos litros de gasolina voce quer encher no tanque do seu carro: "))


if gasolina <= tanque:
   sobrou = tanque - gasolina
   print("O seu tanque sera enchido com sucesso") 
   if sobrou > 0:
        print(f"sobraram {sobrou} litros no tanque")
else:
    passou = gasolina - tanque
    print("Não ha espaço suficiente no tanque para essa quantidade de litros")
    print(f"Passaram {passou} litros")