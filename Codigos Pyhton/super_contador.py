resp = 0
while True:
    print("")
    print("----- MENU -----")
    print("Digite [1] para contar de 1 até 10")
    print("Digite [2] para contar de 10 ate 1")
    print("Digite [3] para sair")
    try:
        resp = int(input("Resposta: "))
        if resp not in [1,2,3]:
            print("Opcao invalida!")
    except ValueError:
        print("Digite apenas numeros inteiros!")
            
    if resp == 1:
        print("Iniciando contagem: ")
        for contador in range (1,11):
            if contador < 10:
                print(contador, end = "..")
            else:
                print(contador, end = "")
    elif resp == 2:
        print("Inicinado contagem regressiva: ")
        for contador in range (10,0, -1):
            if contador > 1:
                print(contador, end="..")
            else:
                print(contador, end="")
    elif resp  == 3:
        print("Encerrando...")
        break
