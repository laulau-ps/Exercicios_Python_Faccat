"""  32) Ler o nome de 2 times e o número de gols marcados na partida (para cada time). Escrever o nome 
do vencedor. Caso não haja vencedor deverá ser impressa a palavra EMPATE.   """        

time_1 = input("Digite o nome do time 1: ")    
gols_time1 = int(input(f"Digite a quantidade de gols que o time {time_1} realizou:"))

time_2 = input("Digite o nome do time 2: ")    
gols_time2 = int(input(f"Digite a quantidade de gols que o time {time_2} realizou:"))

if gols_time1 < gols_time2:
    print(f"{time_2} vencedor!")
elif gols_time2 < gols_time1:
    print(f"{time_1} vencedor!")
else:
    print(f"EMPATE")
    
    

    
    
      
