alunos = ["Clara","Antonio","Henrique","Nico"]
print(f"Lista de alunos: {alunos}")

escolha = int(input("Digite o indice do aluno para confirmar a sua presença: "))
alunos[escolha] = alunos[escolha] + "- confirmado"

print(f"Lista atualizada: {alunos}")