print("Programa idade em dias")

anos = int(input("Quantos anos você tem? "))
meses = int(input("A quantos meses foi seu último aniversário? "))
dias = int(input("Passaram-se quantos dias desde seu último mesversário? "))

idadeEmDias = (anos * 365) + (meses * 30) + dias

print("O total de sua idade em dias é: ", idadeEmDias)