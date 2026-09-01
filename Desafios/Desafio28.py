Nfinal = int(input("Digite o numero que a repetição vai terminar: "))

pares = ""
for i in range(2,Nfinal+1,2):
    pares += f"{i} "
print(f"Numero-PAR {pares}")

print("---"*30)

impares = ""
for i in range(1,Nfinal+1,2):
    impares += f"{i} "  
print(f"Numero-IMPAR {impares}")