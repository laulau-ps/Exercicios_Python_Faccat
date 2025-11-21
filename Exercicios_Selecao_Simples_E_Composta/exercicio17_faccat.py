# 17) Ler as notas da 1a. e 2a. avaliações de um aluno. Calcular a média aritmética simples e escrever uma mensagem que diga se o aluno foi ou não aprovado (considerar que nota igual ou maior que 6 o aluno é aprovado). Escrever também a média calculada.   

nota1 = float(input("Digite o valor da primeira nota do aluno: "))
nota2 = float(input("Digite o valor da segunda nota do aluno: "))

media = (nota1 + nota2) / 2

if media >= 6:
    print(f"Sua média foi: {media}. Você está aprovado!")
else:
    print(f"Sua média foi: {media}. Você está reprovado!")