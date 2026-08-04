pontuacao = int(input("Digite o numero de pontos que vc tem no jogo do dinossauro do google para eu determinar qual é o seu nivel no ranking: "))

if pontuacao >= 0 and pontuacao < 200:
    print("Você esta no ranking (INICIANTE).")
    
elif pontuacao > 199 and pontuacao < 500:
    print("Você esta no ranking (VETERANO).")

elif pontuacao > 499 and pontuacao < 700:
    print("Você esta no ranking (CAMPEÃO).")

elif pontuacao > 699 and pontuacao < 1000:
    print("Você esta no ranking (MESTRE).")

elif pontuacao >= 1000:
    print("Você esta no ranking (LENDARIO).")
    