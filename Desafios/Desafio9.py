grana = float(input("Digite a quantidade de dinhero(em R$) que você possui em sua conta bancaria: "))

Aumento = float(input("Digite o quanto % voce quer que seu dinheiro aumente em sua conta bancaria: "))

grana = grana * (Aumento/100 + 1)

print(f"O dinheiro que voce tem agora em sua conta bancaria é de {grana} R$")