Ncomeço = int(input("Digite o numero que a repetição vai começar: "))
Nfinal = int(input("Digite o numero que a repetição vai terminar: "))
Nsequencia = int(input("Qual é o intervalo entre cada numero: "))

for i in range(Ncomeço,Nfinal+1, Nsequencia):
    print(f"Numero {i}")
