"""54) Modifique o exercício anterior para aceitar somente valores maiores que 0 para N. Caso o valor
informado (para N) não seja maior que 0, deverá ser lido um novo valor para N.   """

N = int(input("Insira um número:"))

while N <= 0:
    N = int(input("Insira um número:"))
else: 
    for i in range(1, N+1):
        print(i)

