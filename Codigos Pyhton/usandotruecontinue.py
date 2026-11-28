print("----- ESCOLA APRENDA OU MORRA -----")

while True:
    try:
        print("Informe a primeira nota do aluno: ")
        nota1 = float(input())
        if nota1 > 10 or nota1 < 0:
            print("Dado invalido! (Digite uma valor de 0 a 10)")
            continue
        break
    except ValueError:
        print("Digite apenas numeros")

while True:
    try:
        print("Informe a segunda nota do aluno: ")
        nota2 = float(input())
        if nota2 > 10 or nota2 < 0:
            print("Dado invalido! (Digite um valor de 0 a 10)")
            continue
        print("--------------------------------")
        break
    except ValueError:
        print("Digite apenas numeros")

print("----------- RESULTADO ----------")

media = (nota1 + nota2)/2

if media >= 9:
    print("MEDIA: ", media)
    print("APROVEITAMENTO: A")
elif media >= 7:
    print("MEDIA: ", media)
    print("APROVEITAMENTO: B")
elif media >=5:
    print("MEDIA: ", media)
    print("APROVEITAMENTO: C")
elif media >= 3:
    print("MEDIA: ", media)
    print("APROVEITAMENTO: D")
elif media >= 1:
    print("MEDIA: ", media)
    print("APROVEITAMENTO: E")
else:
    print("MEDIA: ", media)
    print("APROVEITAMENTO: F ")
    
print("-------------------------------")
