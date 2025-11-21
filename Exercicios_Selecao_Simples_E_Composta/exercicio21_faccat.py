# 21) Ler a hora de início e a hora de fim de um jogo de Xadrez (considere apenas horas inteiras, sem os minutos) e calcule a duração do jogo em horas, sabendo-se que o tempo máximo de duração do jogo é de 24 horas e que o jogo pode iniciar em um dia e terminar no dia seguinte.     

hora_inicio = int(input("Digite a hora de início da partida de xadrez: "))
hora_fim = int(input("Digite a hora do fim da partida de xadrez: "))

if hora_inicio < hora_fim:
    duracao = hora_fim - hora_inicio
else:
    duracao = hora_fim - hora_inicio + 24
    
print(f"A partida durou {duracao} horas")     
