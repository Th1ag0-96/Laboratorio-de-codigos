print("|========== PRATICANDO TABUADA ==========|")
while True:
    try:
        fator1 = int(input("Praticar tabuada do: "))
    except ValueError:
        print("Digite um valor valido")
    else:
        if fator1 < 0:
            print("Valor invalido!")
        else:
            break

fator2, total_erros = 0,0

while fator2 <= 10:
    produto = fator1 * fator2
    while True:
        try:
            resposta = int(input(f"Quanto e {fator1} x {fator2} = "))
        except ValueError:
            print("Digito invalido!")
        else:
            if resposta != produto:
                print("Errado!")
                total_erros = total_erros + 1
            else:
                break

    fator2 = fator2 + 1
print("|========== RESULTADO==========|")
print(f"Total de erros: {total_erros}")
if total_erros == 0:
    print("Parabens, gabaritou o bagulho filho!")
