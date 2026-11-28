###----- Funções de validação de entradas -----###

def validar_entrada(mensagem):
    while True:
        try:
            num = int(input(mensagem))
        except ValueError:
            print("Entrada inválida!")
        else:
            return num

def validar_opcao(mensagem,opcao):
    while True:
        escolha = validar_entrada(mensagem)
        if escolha in opcao:
            return escolha
        print("Essa opção não existe, tente de novo")

###---------- Função para chamar o cabeçalho ----------###

def chamar_cabecalho(nome):
    print("-"*50)
    print(f"{nome.upper():^50}")
    print("-"*50)

###--------- Programa principal ----------###
         
operacoes = {1:"Adição",
             2:"Subtração",
             3:"Multiplicação"}
          
print("="*50)
print(f"{'TABUADA':^50}")
print("="*50)
numero = validar_entrada("Digite um número para ver sua tabuada: ")
for codigo, nome in operacoes.items():
    print(f"Digite {codigo} para {nome}")

opcao = validar_opcao("Digite a operação que deseja efetuar: ", operacoes)

print()
chamar_cabecalho(operacoes[opcao])

for i in range(1,11):
    if opcao == 1:
        print(f"{numero} + {i} = {numero + i}")
    elif opcao == 2:
        print(f"{numero} - {i} = {numero - i}")
    elif opcao == 3:
        print(f"{numero} x {i} = {numero * i}")

print("="*50)
