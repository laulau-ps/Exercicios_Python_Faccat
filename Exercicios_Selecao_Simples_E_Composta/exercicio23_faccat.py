"""23)  Tendo como dados de entrada o nome, a altura e o sexo (M ou F) de uma pessoa, calcule 
e mostre seu peso ideal, utilizando as seguintes fórmulas: 
- para sexo masculino:  peso ideal = (72.7 * altura) - 58 
- para sexo feminino:  peso ideal = (62.1 * altura) - 44.7   """

nome = input("Digite seu nome: ")
altura = float(input("Digite sua altura: "))
sexo = input("Digite seu sexo (F ou M): ")

if sexo == "M" or sexo == "m":
    peso_ideal = (72.7 * altura) - 58
else:
    peso_ideal = (62.1 * altura) - 44.7
    
print(f"Olá {nome}, seu peso ideal seria de: {peso_ideal}kg")    
    
    
