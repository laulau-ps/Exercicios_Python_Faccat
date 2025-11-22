"""  Um posto está vendendo combustíveis com a seguinte tabela de descontos: 
Álcool até 20 litros, desconto de 3% por litro | acima de 20 litros, desconto de 5% por litro 

Gasolina até 20 litros, desconto de 4% por litro | acima de 20 litros, desconto de 6% por litro 

Escreva um algoritmo que leia o número de litros vendidos e o tipo de combustível (codificado da 
seguinte forma: A-álcool, G-gasolina), calcule e imprima o valor a ser pago pelo cliente sabendo-se 
que o preço do litro da gasolina é R$ 3,30 e o preço do litro do álcool é R$ 2,90.    """        

litros_vendidos = float(input("Digite a quantidade de litros vendidos: "))
tipo_combustivel = input("Informe o tipo de combustível usado: G-gasolina | A-álcool ")

if tipo_combustivel == "a" or tipo_combustivel == "A":
    if litros_vendidos <=20:
        valor_final = litros_vendidos * 2.90 * (1 - 0.03)
    else:
        valor_final = litros_vendidos * 2.90 * (1 - 0.05)
else:
    if litros_vendidos <=20:
        valor_final = litros_vendidos * 3.30 * (1 - 0.04)
    else:
        valor_final = litros_vendidos * 3.30 * (1 - 0.06) 
    
print(f"Tipo de combustível: {tipo_combustivel} \n Litros vendidos: {litros_vendidos} \n Valor à pagar: R${valor_final:.2f}")    
    
    
    

    
    
      
