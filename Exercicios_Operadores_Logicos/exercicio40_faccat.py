""" 40) Faça um algoritmo para ler: a descrição do produto (nome), a quantidade adquirida e o preço 
unitário. Calcular e escrever o total (total = quantidade adquirida * preço unitário), o desconto e o total 
a pagar (total a pagar = total - desconto), sabendo-se que: 
- Se quantidade  <= 5  o desconto será de 2% 
- Se quantidade  > 5  e
  quantidade  <=10  o desconto será de 3% 
- Se quantidade  >  10 o desconto será de 5 """
  
nome_produto = input("Digite o nome do produto: ")
qtde_adquirida = int(input("Digite a quantidade adquirida: "))  
preco_unitario = int(input("Digite o preço unitário: "))  

total = qtde_adquirida * preco_unitario 

if qtde_adquirida <=5:
    desconto = total * 0.02
elif qtde_adquirida > 5 and qtde_adquirida <=10:
    desconto = total * 0.03
else:
    desconto = total * 0.05

total_pagar = total - desconto

print(f"Total = R${total} \n Desconto = R${desconto} \n Total a pagar = R${total_pagar}")