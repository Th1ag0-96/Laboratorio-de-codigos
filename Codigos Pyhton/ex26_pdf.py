#Exercicio do PDF nº26

def validar_entrada(mensagem):
    while True:
        try:
            entrada = int(input(mensagem))
        except ValueError:
            print("Entrada inválida!")
        else:
            return entrada
    

a = validar_entrada("Digite um valor inteiro: ")
b = validar_entrada("Digite outro valor inteiro: ")

if a > b:
    print("O primeiro valor é o maior")
elif a < b:
    print("O segundo valor é o maior")
else:
    print("Nao existe valor maior os dois são iguais")
