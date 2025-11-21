print("Programa revendedora de carros")

numeroCarros = int(input("Digite o número de carros vendidos: "))
valorVendas = float(input("Digite o valor total de suas vendas: "))
salarioFixo = float(input("Digite seu salário fixo: "))
valorPorCarro = float(input("Digite o valor recebido por carro vendido: "))

comissaoVendas = valorVendas * 0.05
salarioAtualizado = salarioFixo + comissaoVendas + (numeroCarros * valorPorCarro)

print("Seu salário atualizado é: ", salarioAtualizado)