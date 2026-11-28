#Fazer um prigrama que diga ao usuario se ele esta apto ou não para dirigir

print("===== DETRAN DA SHOPPE =====")
while True:
    print("Digite seu nome:")
    nome = str(input())
    if len(nome) == 0:
        print("Por favor digite seu nome")
    else:
        break
while True:
    print("Digite seu ano de nascimento:") #Tenho que aprender como limitar os caractres de numeros
    ano_nasc = int(input())
    ano = 2026
    if ano_nasc > ano:
        print("Seu ano de nascimento não pode ser maior que o ano atual (2026)")
    elif ano_nasc == ano:
        print ("Seu ano de nascimento não pode ser o mesmo que o ano atual (2026)")
    else:
        break
print("===== STATUS =====")
idade = ano - ano_nasc

if idade >=18:
    apto = True
else:
    apto = False

if apto == True:
    print("NOME:",nome)
    print("IDADE:",idade)
    print("RESULTADO: Esta APTO a dirigir.")
else:
    print("NOME:",nome)
    print("IDADE:",idade)
    print("RESULTADO: NÃO ESTA APTO a dirigir.")
print("===================")
