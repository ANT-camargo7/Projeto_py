carne = float(input("Digite o valor da carne em R$: "))
suco = float(input("Digite o valor do suco em R$: "))
chocolate = float(input("Digite o valor do chocolate em R$: "))

V_total = carne + suco + chocolate 

debito = V_total
credito = V_total * 1.0375
vista = V_total * (1 - 0.051)

print(f"Se voce pagar a vista o valor fica de {vista}R$, se voce pagar com debito o valor ficara de {debito}R$, e se voce for pagar com o credito o valor sera de {credito}R$.")
