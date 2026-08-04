numero1 = float(input("Digite um numero: "))
numero2 = float(input("Digite outro numero: "))

resultado = numero1/numero2

print(f"{numero1}/{numero2} = {resultado} >>>> Sem Formatação")

#Limitando as casas decimais do float NO PRINT
#Função de print -> :.0f
#OBS:   Necessita ser usado no 'f' do print

print(f"{numero1}/{numero2} = {resultado:.2f} >>>> Com Formatação")

#Manipulação de texto string

Palavra = input("Digite uma palavra aleatória: ")
Frase = input("Digite uma frase aleatória: ")

print(Palavra.upper())
print(Palavra.lower())

print(Frase.capitalize())
print(Frase.title())