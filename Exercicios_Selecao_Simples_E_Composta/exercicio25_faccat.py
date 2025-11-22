""" 25) Faça um algoritmo para ler: número da conta do cliente, saldo, débito e crédito. Após, calcular e escrever o saldo atual (saldo atual = saldo - débito + crédito). Também testar se saldo atual for maior ou igual a zero escrever a mensagem 'Saldo Positivo', senão escrever a mensagem 'Saldo Negativo'.     """

numero_conta = int(input("Digite o número de sua conta: "))
saldo = float(input("Digite o saldo da conta: R$"))
debito = float(input("Digite os débitos (saídas) da conta: R$"))
credito = float(input("Digite os créditos (entradas) da conta: R$"))

saldo_atual = saldo - debito + credito

if saldo_atual <0:
    print(f"Seu saldo atual é de: R${saldo_atual}. Saldo negativo")
else:
    print(f"Seu saldo atual é de: R${saldo_atual}. Saldo positivo")
    
    
