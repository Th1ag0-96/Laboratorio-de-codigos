from datetime import datetime
while True:
    try:
        AnoNasc = int(input("Digite seu ano de nascimento: "))
        if (AnoNasc < 1900) or (AnoNasc > 2026):
            print("Digite um numero valido")
        else:
             break
    except ValueError:
        print("Digite um numero inteiro por favor!")
        
ano_atual = datetime.now().year
idade = ano_atual - AnoNasc

if (idade >= 16) and (idade < 18):
        print(f"Sua idade: {idade} anos")
        print("Você ja tem a idade minima pra votar")
elif (idade >= 18):
        print(f"Sua idade: {idade} anos")
        print("Você ja tem a idade obrigatoria pra votar")
else:
        print(f"Sua idade: {idade} anos")
        print("Você ainda não tem idade pra votar")
