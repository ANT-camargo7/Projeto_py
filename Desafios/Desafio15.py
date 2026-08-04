senha =  int(input("Digite uma senha de 4 numeros para outra pessoa tentar adivinhar: "))
tent_senha = int(input("Digite os 4 numeros que você acredita que seja a senha que o outro usuario colocou: "))
 
if senha <= 9999:
    if senha >= 1000:
         if senha == tent_senha:
            print("Você acertou a senha.")
         else: 
            print("Você errou a senha")
            if senha > tent_senha:
                print("A senha é um numero maior do que o que você digitou")
            if senha < tent_senha:
                print("A senha é um numero menor do que o que você digitou")
    else:
        print("Voce não digitou uma senha com 4 digitos.")
else:
     print("Voce não digitou uma senha com 4 digitos.")