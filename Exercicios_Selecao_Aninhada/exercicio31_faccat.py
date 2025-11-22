"""  31) Ler 3 valores (A, B e C) representando as medidas dos lados de um triângulo e escrever se formam 
ou não um triângulo. OBS: para formar um triângulo, o valor de cada lado deve ser menor que a soma 
dos outros 2 lados.  """        

lado_a = float(input("Digite o lado A do triângulo: "))
lado_b = float(input("Digite o lado B do triângulo: "))
lado_c = float(input("Digite o lado C do triângulo: "))

if lado_a < lado_b + lado_c:
    if lado_b < lado_a + lado_c:
        if lado_c < lado_a + lado_b:
            print("Forma um triângulo")
        else:
            print("Não forma um triângulo")        
    else:
        print("Não forma um triângulo")        
else:
    print("Não forma um triângulo")        
    
    
      
