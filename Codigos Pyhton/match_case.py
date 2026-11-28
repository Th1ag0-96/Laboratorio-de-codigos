print("Digite 1 para sim")
print("Digite 2 para talvez")
print("Digite 3 para não")

while True:
    opcao = int(input("Digite uma das opções: "))
    if opcao > 3 or opcao < 0:
        print("Digite um numero valido")
    else:
        break

match opcao:
    case 1:
        print("Sim o quê fí? LOL")
    case 2:
        print("Talvez hoje?")
    case 3:
        print("Então tá...")


