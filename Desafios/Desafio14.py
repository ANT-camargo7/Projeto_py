print("Ola seja bem vindo entrevista de emprego para o cargo de diretor de computação.")

resposta = input("Você veio para a entrevista sim ou não: ")

if resposta == "sim":
    print("Resposta certa")
    resposta = input("Você trouxe o seu curriculo para a entrevista sim ou não: ")
else:
    print("Resposta errada dirija-se para a saida.")
    if resposta == "sim":
        print("Resposta certa.")
        resposta = (input("Você tem experiencia na area de computação sim ou não: ")) 
    else:
        print("Resposta errada dirija-se para a saida.")
        if resposta == "sim": 
            print("Parabens você conseguiu o cargo para diretor de computação.")   
        else:
             print("Resposta errada dirija-se para a saida.")