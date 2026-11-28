print("----- CONTAGEM INTELIGENTE -----")
print("")
n1 = int(input("Contar de: "))
n2 = int(input("Ate: "))

if n1 <= n2:
    print("")
    print("Iniciando contagem progressiva")
    print("---------------------------------")
    while (n1 <= n2):
        if n1 == n2:
            print(n1,'..\nJA!')
            n1 = n1 + 1
        else:
            print(n1,'..')
            n1 = n1 + 1
else:
    print("")
    print("Iniciando contagem regressiva")
    print("--------------------------------")
    while (n1 >= n2):
        if n1 == n2:
            print(n1,"..\nJA!")
            n1 = n1 - 1
        else:
            print(n1,'..')
            n1 = n1 - 1

print("-----------------------------------")
print("contagem finalizada")
