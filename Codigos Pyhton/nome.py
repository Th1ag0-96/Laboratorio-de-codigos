while True:
    print("Digite seu nome e sobrenome")
    nome = input().strip()

    if nome.replace(" ","").isalpha():
        break
    else:
        print("Caractere invalido!")

print("Seu nome é:",nome)
