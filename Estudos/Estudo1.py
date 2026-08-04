lado_quadrado = float(input("Digite o tamanho(cm) do lado de um quadrado hipotetico: "))
area_quadrado = lado_quadrado * lado_quadrado
perimetro_quadrado = lado_quadrado * 4
print(f"A area do quadrado hipotético é de {area_quadrado} cm^2 e seu perimetro é de {perimetro_quadrado}cm.")

base_retangulo = float(input("Digite o tamanho(cm) da base de um retangulo hipotetico: "))
altura_retangulo = float(input("Digite o tamanho(cm) da altura do mesmo retangulo hipotetico: "))
perimetro_retangulo = base_retangulo * 2 + altura_retangulo * 2
area_retangulo = base_retangulo * altura_retangulo
print(f"Esse retangulo hipotético tem sua area de {area_retangulo} cm e seu perimetro {perimetro_retangulo} cm.")

raio_circulo = float(input("Digite o tamanho(cm) do raio de um circulo hipotético: "))
area_circulo = raio_circulo ** 2 * 3.14
perimetro_circulo = 2 * 3.14 * raio_circulo
print(f"A area do circulo hipotético é de {area_circulo} cm^2 já seu perimetro é de {perimetro_circulo}cm.")

lado_tri_maior = float(input("Digite o tamanho(cm) do maior lado de um triangulo hipotético: "))
lado_tri_menor1 = float(input("Digite o tamanho(cm) de um dos lados menores do mesmo triangulo hipotético: "))
lado_tri_menor2 = float(input("Digite o tamanho(cm) do outro menor lado do mesmo triangulo hipotético: "))
if lado_tri_menor1 + lado_tri_menor2 > lado_tri_maior:
    perimetro_triangulo = lado_tri_maior + lado_tri_menor1 + lado_tri_menor2
    print(f"O perimetro desse triângulo hipotético é de {perimetro_triangulo} cm. ")
else:
    print("Não é possivel existir um triangulo com essas medidas de lados.")