#Usando a estrutura de repetição while
print("========== TABUADA ==========")
fator1 = int(input("Digite um valor: "))
fator2 = 0
while fator2 <= 10:
    produto = fator1 * fator2
    print(f"{fator1} X {fator2} = {produto}")
    fator2 = fator2 + 1

#Agora usando o loop For
print("===== TABUADA =====")
fator1 = int(input("Digite um valor: "))
for fator2 in range (0,11):
    produto = fator1 * fator2
    print(f"{fator1} X {fator2} = {produto}")
