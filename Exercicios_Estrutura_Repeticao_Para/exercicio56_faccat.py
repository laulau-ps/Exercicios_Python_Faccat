"""56) Ler um valor inteiro (aceitar somente valores entre 1 e 10) e escrever a tabuada de 1 a 10 do valor
lido.  """

numero = int(input("Insira um número:"))

while numero <1 or numero >11:
    numero = int(input("Insira um número:"))
else:
    for i in range (1, 11):
        tabuada = numero * i
        print(f"{numero} * {i} = {tabuada}")
        i+=1
    

