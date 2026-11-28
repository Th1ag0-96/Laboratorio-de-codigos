#Programa: Delirio Bolsonarista
#Fazer um algoritmo que leia o numero inteiro:22 MAS mostre na saida 13

print("---------- VOTAÇÃO ----------")
resp = ("s").lower()

while resp == ("s"):
    print("")
    print("Em quem você vai votar? [13 ou 22]")
    print("-"*35)

    while True:
        try:
            voto = int(input("Digite o numero do seu candidato: "))
            if voto not in [13,22]:
                print("Digite apenas 13 ou 22")
            else:
                print("Você votou 13")
                break
        except ValueError:
            print("Digite um numero valido!")

    print("Deseja votar novamente? [S/N]")
    
    while True:
        resp = input().lower()
        if resp not in ["s","n"]:
            print("Digite apenas S para 'SIM' ou N para 'NÂO'")
        else:
            break

print("-"*35)
print("FIM")


        
