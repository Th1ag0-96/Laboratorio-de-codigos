print("Bem-vindo(a), como se chama?")
nome = input()
while True:
    print("Oi ", nome, " vamos começar esse pequeno questionario?")
    print("Sim ou não?")
    resp = input().lower()
    if resp == "sim" or resp == "s":
        print("Ótimo vamos começar")
        break
    elif resp == "não" or resp == "nao" or resp == "n":
        print("Então tchau!")
        exit()
    else:
        print("Por favor apenas responda com sim ou não")

while True:
    print("O Brasil vai trazer o hexa esse ano, sim ou não?")
    resposta = input().lower()
    if resposta == "sim" or resposta == "s":
        print("Quanto otimismo! A esperança é a ultima que morre!")
        break
    elif resposta == "não" or resposta == "nao" or resposta == "n":
        print("Compreensivel, ta dificil de acreditar desde 2014...")
        break
    else:
        print("Resposta invalida, tente responder apenas com 'sim' ou 'não'")
