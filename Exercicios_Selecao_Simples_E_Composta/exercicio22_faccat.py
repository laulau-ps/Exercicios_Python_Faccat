# 22) A jornada de trabalho semanal de um funcionário é de 40 horas. O funcionário que trabalhar mais de 40 horas receberá hora extra, cujo cálculo é o valor da hora regular com um acréscimo de 50%. Escreva um algoritmo que leia o número de horas trabalhadas em um mês, o salário por hora e escreva o salário total do funcionário, que deverá ser acrescido das horas extras, caso tenham sido trabalhadas (considere que o mês possua 4 semanas exatas).    

hora_trabalhadas = int(input("Digite a quantidade de horas trabalhadas no mês: "))    
salario_hora = float(input("Digite seu salário por hora: "))    

salario_total = hora_trabalhadas * salario_hora

if hora_trabalhadas <=160:
    print(f"Seu salário total é de: R${salario_total}")
else:
    horas_extras = hora_trabalhadas - 160
    salario_com_extra = salario_total + (salario_hora * 1.5 * horas_extras)
    print(f"Seu salário total é de: R${salario_com_extra}")
    
    
