"""  Uma fruteira está vendendo frutas com a seguinte tabela de preços: 
Até 5 Kg 
Morango  - R$ 2,50 por Kg 
Maçã - R$ 1,80 por Kg 

Acima de 5 Kg 
Morango - R$ 2,20 por Kg 
Maçã - R$ 1,50 por Kg 

Se o cliente comprar mais de 8 Kg em frutas ou o valor total da compra ultrapassar R$ 25,00, receberá 
ainda um desconto de 10% sobre este total. Escreva um algoritmo para ler a quantidade (em Kg) de 
morangos e a quantidade (em Kg) de maças adquiridas e escreva o valor a ser pago pelo cliente.     """        

qtde_macas = int(input("Informe a quantidade em kg de maçãs compradas: "))
qtde_morangos = int(input("Informe a quantidade em kg de morangos compradas: "))


if qtde_macas <=5:
    valor_macas = qtde_macas * 1.80
else:
    valor_macas = qtde_macas * 1.50
    
if qtde_morangos <=5:
    valor_morangos = qtde_morangos * 2.50
else:
    valor_morangos = qtde_morangos * 2.20

valor_final = valor_morangos + valor_macas

if valor_final >25 or qtde_macas + qtde_morangos >8:
    valor_final = valor_final * (1 - 0.10)
    
print(f"Valor a ser pago: R${valor_final}")    
    
        
    
    
        
      
