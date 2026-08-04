nome = input("Digite o nome do seu usuario do nosso site: ")
senha = input("Digite a senha da sua conta: ")
print("O cadastro foi realizado com sucesso agora faça o login")

nome2 = input("Digite o mesmo nome de usuario que foi digitado anteriormente: ")
senha2 = input("Digite a mesma senha que você digitou antes: ")

if nome == nome2 and senha == senha2:
    print("O login foi realizado com sucesso.")
else:
    print("As informações na coincidem tente novamente reiniciando o site.")