print("Programa novo salário")

salarioAtual = float(input("Digite seu salário mensal atual: "))
percentualReajuste = float(input("Digite o percentual de reajuste: "))

novoSalario = (percentualReajuste / 100) * salarioAtual + salarioAtual

print("Seu novo salário é: ", novoSalario)