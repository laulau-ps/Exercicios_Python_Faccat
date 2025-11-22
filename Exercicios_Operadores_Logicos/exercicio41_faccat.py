""" 41) Faça um algoritmo para ler as 3 notas obtidas por um aluno nas 3 verificações e a média dos 
exercícios que fazem parte da avaliação. Calcular a média de aproveitamento, usando a fórmula abaixo 
e escrever o conceito do aluno de acordo com a tabela de conceitos mais abaixo: 
(N1 + N2 * 2 + N3 * 3 + Média_dos_Exercícios) / 7 

A atribuição de conceitos obedece a tabela abaixo: 
>= 9.0 = A
>= 7.5 e < 9.0 = B
>= 6.0 e < 7.5 = C
< 6.0 = D

"""
  
nota1 = float(input("Digite a primeira nota do aluno: "))
nota2 = float(input("Digite a segunda nota do aluno: "))
nota3 = float(input("Digite a terceira nota do aluno: "))
media_exercicios = float(input("Digite a média dos exercícios: "))

media = (nota1 + nota2 * 2 + nota3 * 3 + media_exercicios) / 7

if media >= 9.0:
    print("A")
elif media >=7.5 and media < 9.0:
    print("B")
elif media >=6.0 and media < 7.5:
    print("C")
else:
    print("D")
    
    
    