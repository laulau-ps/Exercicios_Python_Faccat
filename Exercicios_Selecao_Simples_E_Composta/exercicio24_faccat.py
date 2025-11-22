""" 24) Ler o salário fixo e o valor das vendas efetuadas pelo vendedor de uma empresa. Sabendo-se que ele recebe uma comissão de 3% sobre o total das vendas até R$ 1.500,00 mais 5% sobre o que ultrapassar este valor, calcular e escrever o seu salário total.    """

salario_fixo = float(input("Digite seu salário fixo: R$"))  
valor_vendas = float(input("Digite o valor de suas vendas: R$"))  

if valor_vendas <=1500.00:
    salario_final = salario_fixo + (valor_vendas * 0.03)
else:
    comissao_extra = valor_vendas - 1500
    salario_final = salario_fixo + (1500 * 0.03) + (comissao_extra * 0.05)
    
print(f"Seu salário final, com o acréscimo da comissão, é de: R${salario_final}")    
    
