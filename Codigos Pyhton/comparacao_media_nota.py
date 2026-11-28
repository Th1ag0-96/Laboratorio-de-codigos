##Comparação de media de notas entre dois alunos

print("---------------------------------")
print("===== INSTITUIÇÃO DE ENSINO =====")
print("---------------------------------")
print("===== DADOS DO ALUNO =====")

while True:
    print("Digite o nome do aluno 1:")
    aluno1 = input("Aluno:") 
    if aluno1.replace(" ","").isalpha():
        break
    else:
        print("Caractere invalido!")

while True:
    print("Digite o nome do aluno 2:")
    aluno2 = input("Aluno:")
    if aluno2.replace(" ","").isalpha():
        break
    else:
        print("Caractere invalido!")

#NOTAS DO ALUNO 1

print("===== NOTA DO ALUNO ===== ")
while True:
    try:
        print("Digite a primeira nota do aluno:",aluno1)
        nota1_aluno1 = float(input())
        print("--------------------------------------")
        break
    except ValueError:
        print("Digite apenas numeros")

while True:
    if nota1_aluno1 > 10 or nota1_aluno1 < 0:
        print("Dado invalido, digite novamete")
    else:
        break

while True:
    try:
        print("Digite a segunda nota do aluno:",aluno1)
        nota2_aluno1 = float(input())
        print("--------------------------------------")
        break
    except ValueError:
        print("Digite apenas numeros")

while True:
    if nota2_aluno1 > 10 or nota2_aluno1 < 0:
        print("Dado invalido, digite novamente")
    else:
        break

#NOTAS DO ALUNO 2

while True:
    try:
        print("Digite a primeira nota do aluno:",aluno2)
        nota1_aluno2 = float(input())
        print("--------------------------------------")
        break
    except ValueError:
        print("Digite apenas numeros")

while True:
    if nota1_aluno2 > 10 or nota1_aluno2 < 0:
        print("Dado invalido, digite novamente")
    else:
        break

while True:
    try:
        print("Digite a segunda nota do aluno:",aluno2)
        nota2_aluno2 = float(input())
        print("--------------------------------------")
        break
    except ValueError:
        print("Digite apenas numeros")

while True:
    if nota2_aluno2 > 10 or nota2_aluno2 < 0:
        print("Dado invalido, digite novamente")
    else:
        break

#CALCULAR A MEDIA DO ALUNO 1

media = (nota1_aluno1 + nota2_aluno1) / 2
aprovacao = 7 - media
nota_max = 10

print("======= RESULTADO ======== ")
if media >= 7:
    print("Nome do aluno:",aluno1)
    print("Media final:", media)
    if media == nota_max:
        print("Parabéns! Você alcancou a nota maxima!")
    elif media >= 7 and media < nota_max:
        print("Para alcancar a pontuação maxima restou:", nota_max - media,"pontos")
    print("SITUAÇÃO: APROVADO")
elif media >= 6 and media < 7:
    print("Nome do aluno:",aluno1)
    print("Media final:",media)
    print("Pontos restantes para ser aprovado:",aprovacao)
    print("Situação: RECUPERAÇÃO")
else:
    print("Nome do aluno",aluno1)
    print("Media final", media)
    print("Pontos restantes para ser aprovado:",aprovacao)
    print("Situação: REPROVADO")
print("--------------------------")

#CALCULAR A MDEIA DO ALUNO ALUNO 2
    
media = (nota1_aluno2 + nota2_aluno2) /2
aprovacao = 7 - media
nota_max = 10

if media >= 7:
    print("Nome do aluno",aluno2)
    print("Media final", media)
    if media == nota_max:
        print("Parabéns você alcançou a nota maxima!")
    elif media >= 7 and media < nota_max:
        print("Para alcançar a pontuação maxima restou:", nota_max - media,"pontos")
    print("SITUAÇÃO: APROVADO")
elif media >= 6 and media < 7:
    print("Nome do aluno",aluno2)
    print("Media final",media)
    print("Pontos restantates para ser aprovado:", aprovacao,"pontos")
    print("Situação: RECUPERAÇÃO")
else:
    print("Nome do aluno",aluno2)
    print("Media final", media)
    print("Pontos restantes para ser aprovado:", aprovacao,"pontos")
    print("SITUAÇÃO: REPROVADO")

print("========================= ")
