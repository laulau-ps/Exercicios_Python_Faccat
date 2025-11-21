# 19) Ler dois valores (considere que não serão lidos valores iguais) e escrever o maior deles.    

valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))

if valor1 < valor2:
    print(f"Maior valor: {valor2}")
else: 
    print(f"Maior valor: {valor1}") 
