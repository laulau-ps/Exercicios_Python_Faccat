# 16) As maçãs custam R$ 1,30 cada se forem compradas menos de uma dúzia, e R$ 1,00 se forem compradas pelo menos 12. Escreva um programa que leia o número de maçãs compradas, calcule e escreva o custo total da compra.  

macas_compradas = int(input("Digite a quantidade de maçãs compradas: "))

if macas_compradas < 12:
    custo_maca = macas_compradas * 1.30
else:
    custo_maca = macas_compradas * 1
    
print(f"O custo total da compra foi de: R${custo_maca}")