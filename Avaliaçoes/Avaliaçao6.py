tempo = float(input("Digite quantos minutos se passaram enquanto voce fazia alguma coisa que não me interessa: "))

horas = tempo / 60
dias = horas / 24

print(f"Se passaram {tempo} minutos")
print(f"Se passaram {horas} horas.")
print(f"Se passaram {dias} dias.")

if dias == 1:
    print("Esse tempo da exatamente 1 dia.")
elif dias < 1:
    print("Esse tempo da menos que um dia.")
elif dias > 1:
    print("Esse tempo da mais de 1 dia.")