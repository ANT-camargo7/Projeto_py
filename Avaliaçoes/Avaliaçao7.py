horas_trabalhadas = int(input("Digite quantas horas você trabalhou: "))
tarefas_feitas = int(input("Digite quantas tarefas da sua lista de pendencias você fez: "))

if horas_trabalhadas >= 5:
    print("Você trabalhou uma quantidade de horas igual ou superior a que lhe foram requisitadas. PARABENS!")
else:
    print("Você não trabalhou a quantidade de horas necessarias. Se isso venha a se repetir teremos que  convida-lo a se retirar de nosssa empresa.")
 
print("-"*100)

if tarefas_feitas >= 4:
    print("Você fez uma quantidade de tarefas igual ou superior a que lhe foram requisitadas.PARABENS!")
else:
     print("Você não fez a quantidade de tarefas necessarias. Se isso venha a se repetir teremos que convida-lo a se retirar de nosssa empresa.")