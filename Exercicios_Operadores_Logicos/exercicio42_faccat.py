""" 42) Uma empresa quer verificar se um empregado está qualificado para a aposentadoria ou não. Para 
estar em condições, um dos
 seguintes requisitos deve ser satisfeito: 
 - Ter no mínimo 65 anos de idade. 
 - Ter trabalhado no mínimo 30 anos. 
 - Ter no mínimo 60 anos  e
 ter trabalhado no mínimo 25 anos. 
Com base nas informações acima, faça um algoritmo que leia: o número do empregado (código), o ano 
de seu nascimento e o ano de seu ingresso na empresa. O programa deverá escrever a idade e o tempo 
de trabalho do empregado e a mensagem 'Requerer aposentadoria'  ou  'Não requerer'. 

"""
  
codigo_empregado = int(input("Digite o código do funcionário: "))
ano_nasc = int(input("Informe o ano de nascimento do funcionário: "))
ano_ingresso = int(input("Informe o ano de seu ingresso na empresa: "))

idade = 2025 - ano_nasc
tempo_de_trabalho = 2025 - ano_ingresso

if idade >=65 or tempo_de_trabalho >=30:
    print(f"Idade: {idade} \n Tempo de trabalho: {tempo_de_trabalho} \n Requerer aposentadoria")
elif idade>=60 and tempo_de_trabalho>=25:
    print(f"Idade: {idade} \n Tempo de trabalho: {tempo_de_trabalho} \n Requerer aposentadoria")
else:
    print(f"Idade: {idade} \n Tempo de trabalho: {tempo_de_trabalho} \n Não requerer aposentadoria")
    
    
    
    