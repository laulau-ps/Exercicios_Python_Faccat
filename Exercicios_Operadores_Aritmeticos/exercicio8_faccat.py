print("Programa eleitores")

totalEleitores = int(input("Digite o total de eleitores do município: "))
votosBrancos = int(input("Digite o total de votos brancos: "))
votosNulos = int(input("Digite o total de votos nulos: "))
votosValidos = int(input("Digite o total de votos válidos: "))

porcentagemBrancos = votosBrancos / totalEleitores * 100  
porcentagemNulos =  votosNulos / totalEleitores * 100
porcentagemValidos = votosValidos / totalEleitores * 100

print("Porcentagem de votos brancos: ", porcentagemBrancos, "%")
print("Porcentagem de votos nulos: ", porcentagemNulos, "%")
print("Porcentagem de votos válidos: ", porcentagemValidos, "%")




