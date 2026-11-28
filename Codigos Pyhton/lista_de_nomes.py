# Lista de nomes teste #1

#Variáveis declaradas
nomes = []
resposta = "s"

#Funções pra validar a entrada do usuario

def validar_entrada1(mensagem):
    while True:
        entrada1 = input(mensagem).strip()
        if entrada1.replace(" ","").isalpha():
            return entrada1
        print("Digite apenas letras, não números!")
        
def validar_entrada2(mensagem):
    while True:
        resp = input(mensagem).strip().lower()
        if resp in ["s","n"]:
            return resp
        print("Digite 's' para SIM ou 'n' para NÃO")

#loop pra continuar o programa enquanto a 'resposta' seja igual 's' de Sim

while resposta == "s":
    nome = validar_entrada1("Digite um nome: ")
    nomes.append(nome)

    resposta = validar_entrada2("Deseja registrar mais um nome? [S/N] ")

print("Lista de nomes:", nomes)
