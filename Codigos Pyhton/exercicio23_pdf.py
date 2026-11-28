# Exercicio No 23 - Promocao Dia das Mulheres (Python, sem modulos)
# Original em VisuAlg por: Thiago Neves Amorim feito por Claude IA


# ---------- FUNCOES (calculam ou leem e DEVOLVEM um valor) ----------

# Le o sexo ate vir um valor valido e devolve sempre em maiuscula
def ler_sexo():
    while True:
        resposta = input("Digite seu sexo [M/F]: ").strip().upper()
        if resposta == "M" or resposta == "F":
            return resposta
        print("Digite 'M' para MASCULINO ou 'F' para FEMININO")


# Le o valor da compra ate vir um valor maior que zero
def ler_valor_compra():
    while True:
        try:
            # troca virgula por ponto, porque no Python decimal usa ponto
            valor = float(input("Digite o valor total das suas compras R$ ").replace(",", "."))
        except ValueError:
            print("Digite um numero valido")
            continue
        if valor > 0:
            return valor
        print("Digite um valor maior que zero")


# Regra de negocio: percentual de desconto de acordo com o sexo
def obter_desconto(sexo):
    if sexo == "M":
        return 5
    else:
        return 13


# Aplica o desconto (em %) sobre o valor
def calcular_total(valor, percentual):
    return valor - (valor * percentual / 100)


# ---------- "PROCEDIMENTO" (so mostra na tela, nao devolve nada) ----------

def exibir_resumo(nome, sexo, perc, valor, total):
    print()
    print("=========== SUPERMERCADO COISA BOA ============")
    print("Nome:", nome, " Sexo:", sexo)
    print(f"Valor da compra: R${valor:.2f}")
    print(f"Desconto especial: {perc:g}%")
    print(f"Total a pagar: R${total:.2f}")
    print("-----------------------------------------------")


# ---------- PROGRAMA PRINCIPAL (so conta a historia) ----------

nome = input("Digite seu nome: ")
sexo = ler_sexo()
desconto = obter_desconto(sexo)
valor_compra = ler_valor_compra()
total_a_pagar = calcular_total(valor_compra, desconto)

exibir_resumo(nome, sexo, desconto, valor_compra, total_a_pagar)
