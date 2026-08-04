funcionarios = ["nico","Antonio","Henrique","Murilo","clara","Neymar","CR7","BOB"]
funcionarios_banidos = ["Neymar","CR7","Murilo"]

seu_nome = input("Digite o seu nome: ")

if seu_nome in funcionarios:
    print("Você é um funcionario da empresa.")
    if seu_nome not in funcionarios_banidos:
        print("Voce pode entrar na festa.")
    else:
        print("Você não podera entrar na festa.")
else:
    print("Cara vc nem é um funcionario o que vc esta fazendo aqui?")