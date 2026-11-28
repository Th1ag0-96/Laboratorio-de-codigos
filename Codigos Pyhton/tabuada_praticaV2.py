def ler_inteiro(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Digite um valor válido!")
        else:
            return valor

def ler_valor_positivo(mensagem):
    while True:
        valor = ler_inteiro(mensagem)
        if valor < 0:
            print("Valores negativos não são permitidos!")
        else:
            return valor

print("=============== TABUADA PRATICA ================")
print("")
fator1 = ler_valor_positivo("Praticar tabuada do: ")
total_erros = 0

for fator2 in range (0,11):
    produto = fator1 * fator2
    resposta = ler_inteiro(f"Quanto é {fator1} X {fator2} = ")
    if resposta != produto:
        print("Resposta errada!")
        print(f"A resposta correta é {produto}")
        total_erros += 1

print("================= RESULTADO ===============")
if total_erros == 0:
    print("Parabens gabaritou hein fí!")
else:
    print(f"Total de erros = {total_erros}")




