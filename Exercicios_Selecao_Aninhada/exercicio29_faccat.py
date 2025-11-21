# 29) Ler 3 valores (considere que não serão informados valores iguais) e escrever a soma dos 2 maiores.        

valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
valor3 = float(input("Digite o terceiro valor: "))

if valor1 < valor2 and valor2 < valor3:
    soma_maiores = valor2 + valor3
elif valor2 < valor1 and valor2 < valor3:
    soma_maiores = valor1 + valor3
else:
    soma_maiores = valor2 + valor1
    
print(f"A soma dos maiores números digitados é: {soma_maiores}")    
