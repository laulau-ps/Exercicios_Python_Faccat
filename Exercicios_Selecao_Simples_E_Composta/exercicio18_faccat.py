# 18) Ler o ano atual e o ano de nascimento de uma pessoa. Escrever uma mensagem que diga se ela poderá ou não votar este ano (não é necessário considerar o mês em que a pessoa nasceu).   

ano_atual = int(input("Digite o ano atual: "))
ano_nascimento = int(input("Digite o ano em que você nasceu: "))

idade = ano_atual - ano_nascimento

if idade >=16:
    print("Poderá votar este ano.")
else:
    print("Não poderá votar este ano.")
