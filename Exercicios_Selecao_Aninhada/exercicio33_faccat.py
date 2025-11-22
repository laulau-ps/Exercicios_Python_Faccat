""" 33) Ler dois valores e imprimir uma das três mensagens a seguir: 
 'Números iguais', caso os números sejam iguais 
' Primeiro é maior', caso o primeiro seja maior que o segundo; 
' Segundo maior', caso o segundo seja maior que o primeiro.    """        

valor1 = int(input("Digite o primeiro valor: "))
valor2 = int(input("Digite o segundo valor: "))

if valor1 == valor2:
    print("Números iguais")
elif valor2 < valor1:
    print("Primeiro número é maior")
else:
    print("Segundo número é maior")
    
    
    
    

    
    
      
