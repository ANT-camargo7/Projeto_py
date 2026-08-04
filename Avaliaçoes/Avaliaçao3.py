base_retangulo = float(input("Digite o tamanho(cm) da base de um retangulo hipotetico: "))

altura_retangulo = float(input("Digite o tamanho(cm) da altura do mesmo retangulo hipotetico: "))
  
perimetro_retangulo = base_retangulo * 2 + altura_retangulo * 2
area_retangulo = base_retangulo * altura_retangulo
diagonal = (base_retangulo **2 + altura_retangulo **2) ** 0.5
diferença = base_retangulo - altura_retangulo   
     
print(f"Esse retangulo hipotético tem sua area de {area_retangulo} cm , seu perimetro {perimetro_retangulo} cm , sua diagonal é  de {diagonal} cm e por fim sua diferença é de {diferença} cm.")