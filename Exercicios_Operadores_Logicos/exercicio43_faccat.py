""" 43) ler 3 lados e informar se é um triangulo equilatero, isosceles, escaleno ou se não forma um triangulo

"""
  
lado_a = float(input("Informe o tamanho do lado A: "))
lado_c = float(input("Informe o tamanho do lado B: "))
lado_b = float(input("Informe o tamanho do lado C: "))

if lado_a < lado_b + lado_c and lado_b < lado_a + lado_c and lado_c < lado_b + lado_a:
    if lado_a == lado_b and lado_b == lado_c:
        print("Triângulo Equilátero")
    elif lado_a == lado_b or lado_b == lado_c or lado_a == lado_c:
        print("Triângulo Isósceles")
    else:
        print("Triângulo Escaleno")
else:
        print("Não é possível formar um triângulo")
         
        
        
    
    
    
    