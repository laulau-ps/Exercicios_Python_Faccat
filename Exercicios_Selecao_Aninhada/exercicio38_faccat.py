"""  38) Faça um algoritmo para ler um número que é um código de usuário. Caso este código seja 
diferente de um código armazenado internamente no algoritmo (igual a 1234) deve ser apresentada a 
mensagem 'Usuário inválido!'. Caso o Código seja correto, deve ser lido outro valor que é a senha. Se 
esta senha estiver incorreta (a certa é 9999) deve ser mostrada a mensagem 'senha incorreta'. Caso a 
senha esteja correta, deve ser mostrada a mensagem 'Acesso permitido'.      """        


codigo_user = int(input("Digite seu código: "))

if codigo_user != 1234:
    print("Usuário inválido!")
else:
    senha_user = int(input("Digite sua senha: "))
    if senha_user != 9999:
        print("Senha incorreta!")
    else:
        print("Acesso permitido")


    
        
    
    
        
      
