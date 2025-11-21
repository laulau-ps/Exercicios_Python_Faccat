# 27) Ler um valor e escrever se é positivo, negativo ou zero.      

#estrutura de repetição aninhada (if => elif => else)

valor = float(input("Digite um valor: "))     

if valor < 0:
    print("Negativo")
elif valor > 0:
    print("Positivo")
else:
    print("Igual a zero")
