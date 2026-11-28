n1 = int(input("Contar de: "))
n2 = int(input("Ate : "))

if n1 <= n2:
    print("Inicinado contagem progressiva: ")
    for n1 in range (n1,n2 + 1):
        print(n1)
else:
    print("Inicinado contagem regressiva: ")
    for n1 in range (n1, n2 -1, -1):
        print(n1)

print("Fim da contagem")

