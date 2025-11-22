""" 26) Faça um algoritmo para ler: quantidade atual em estoque, quantidade máxima em estoque e quantidade mínima em estoque de um produto. Calcular e escrever a quantidade média ((quantidade média = quantidade máxima + quantidade mínima)/2). Se a quantidade em estoque for maior ou igual a quantidade média escrever a mensagem 'Não efetuar compra', senão escrever a mensagem 'Efetuar compra'.     """

qtde_atual = int(input("Digite a quantidade atual do produto em estoque: "))
qtde_maxima = int(input("Digite a quantidade máxima de estoque do produto: "))
qtde_minima = int(input("Digite a quantidade mínima de estoque do produto: "))

qtde_media = (qtde_maxima + qtde_minima) / 2

if qtde_atual <= qtde_media:
    print(f"Quantidade média = {qtde_media}. \n Efetuar compra")
else:
    print(f"Quantidade média = {qtde_media}. \n Não efetuar compra")

    
    
    
