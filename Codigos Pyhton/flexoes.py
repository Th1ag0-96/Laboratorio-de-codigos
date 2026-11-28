soma = 0
serie = 1

print("============== CONTAGEM DE FLEXOES =================")
print("Bem vindo chefe!")
while serie <= 3:
    print(serie,"a REPETICAO")
    flexao = int(input("Numero de flexoes feitas: "))
    print("-----------------------------------------------")

    if serie == 1:
        maior = flexao
        menor = flexao
    elif flexao > maior:
        maior = flexao
    elif flexao < menor:
        menor = flexao

    soma = soma + flexao
    serie = serie + 1

print("================ RESULTADO =========================")
print("TOTAL DE FLEXOES: ", soma)
print("MAIOR NUMERO DE FLEXOES: ",  maior)
print("MENOR NUMERO DE FLEXOES: ", menor)
