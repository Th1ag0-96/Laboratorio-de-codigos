print("----- CONTAGEM INTELIGENTE 2 -----")
print("")
n1 = int(input("Contar de: "))
n2 = int(input("Ate: "))
print("")
print("-" *35)

if n1 <= n2:
    print("Iniciando contagem progressiva: ")
    print("")
    for n1 in range (n1,n2 +1):
        if n1 == n2:
            print(n1)
            print("")
            print("JA!")
        else:
            print(n1)
else:
    print("Iniciando contagem regressiva: ")
    print("")
    for n1 in range (n1,n2 -1, -1):
        if n1 == n2:
            print(n1)
            print("")
            print("JA!")
        else:
            print(n1)

print("")
print("-"*35)  
print("contagem finalizada!")
