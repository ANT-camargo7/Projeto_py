prod1v = float(input("Digite o valor do primeiro produto em R$: "))
prod2v = float(input("Digite o valor do segundo produto em R$: "))
prod3v = float(input("Digite o valor do terceiro produto em R$: "))

prod1n = input("Digite o nome do primeiro produto: ")
prod2n = input("Digite o nome do segundo produto: ")
prod3n = input("Digite o nome do terceiro produto: ")

print("-"*30)
print("Lista de compras.")
print(f"{prod1n} {prod1v} R$.")
print(f"{prod2n} {prod2v} R$.")
print(f"{prod3n} {prod3v} R$.")
V_total = prod3v + prod2v + prod1v

print(f"o valor total da sua compra sera de {V_total}R$.")

parcela12 = V_total / 12
parcela6 = V_total / 6
parcela4 = V_total / 4

print(f"Se vc parcelar em 12 partes cada parte custara {parcela12} R$, em 4  partes cada parcela custara {parcela4} R$ e em 6 partes cada parte custara {parcela6}")