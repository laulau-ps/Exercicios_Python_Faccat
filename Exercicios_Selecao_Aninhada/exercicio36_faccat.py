"""  36) Escreva um algoritmo que leia as idades de 2 homens e de 2 mulheres (considere que as idades 
dos homens serão sempre diferentes entre si, bem como as das mulheres). Calcule e escreva a soma 
das idades do homem mais velho com a mulher mais nova, e o produto das idades do homem mais 
novo com a mulher mais velha.    """        

mulher_1 = int(input("Digite a idade da 1ª mulher: "))
mulher_2 = int(input("Digite a idade da 2ª mulher: "))

if mulher_1 < mulher_2:
    mulher_mais_velha = mulher_2
    mulher_mais_nova = mulher_1
else:
    mulher_mais_velha = mulher_1
    mulher_mais_nova = mulher_2

homem_1 = int(input("Digite a idade do 1º homem: "))
homem_2 = int(input("Digite a idade do 2º homem: "))
    
if homem_1 < homem_2:
    homem_mais_velho = homem_2
    homem_mais_novo = homem_1
else:
    homem_mais_velho = homem_1
    homem_mais_novo = homem_2
    
soma = homem_mais_velho + mulher_mais_nova
produto = homem_mais_novo * mulher_mais_velha

print(f"Soma da idade do homem mais velho com a mulher mais nova: {soma} \n Produto do homem mais novo com a mulher mais velha: {produto}")    

    
    
      
