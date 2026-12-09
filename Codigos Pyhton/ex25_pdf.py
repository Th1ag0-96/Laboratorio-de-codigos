#Exercicio do PDF nº25

def validar_entrada(mensagem):
    while True:
        try:
            entrada = float(input(mensagem))
        except ValueError:
            print("Entrada inválida!")
        else:
            return entrada

def forma_triangulo(a,b,c):
    if a >= (b + c) or b >= (a + c) or c >= (b + a):
        return False
    else:
        return True

a = validar_entrada("Primeiro segmento: ")
b = validar_entrada("Segundo segmento: ")
c = validar_entrada("Terceiro segmento: ")

if forma_triangulo(a,b,c):
    print("Forma um triângulo!")
else:
    print("Não é possivel formar um triângulo!")
