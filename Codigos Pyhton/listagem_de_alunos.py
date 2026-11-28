# Listagem da turma
"""Exercicio do curso de algoritmo e programação reescrito em Python"""

# Aula 14

TOTAL_ALUNOS = 4


###---------- Funções para ler a nota do aluno ----------###

def ler_nota(numero):
    while True:
        try:
            nota = float(input(f"Informe a {numero}o. nota do aluno: "))
            if nota >= 0 and nota <= 10:
                return nota
            print("Digite um numero entre 0 e 10")
        except ValueError:
            print("Entrada inválida!")


###---------- Função para calcular a media do aluno ----------###

def calcular_media(n1,n2):
    return (n1 + n2) / 2

###---------- Verficar se o aluno foi aprovado ou reprovado -----------###

def verificar_situacao_aluno(m):
    resultado = ""
    if m >= 7:
        resultado = "APROVADO"
    elif m >= 6:
        resultado = "RECUPERAÇÃO"
    else:
        resultado = "REPROVADO"
    return resultado
            
###---------- Programa principal ----------###

nomes = []
medias = []
soma_medias = 0
situacoes = []
alunos_acima_media = 0
            
for i in range (1,TOTAL_ALUNOS + 1):
    print(f"{i}o. Aluno")
    nome = input("Nome: ")
    nota1 = ler_nota(1)
    nota2 = ler_nota(2)
    media = calcular_media(nota1,nota2)
    situacao = verificar_situacao_aluno(media)
    
    nomes.append(nome)
    medias.append(media)
    situacoes.append(situacao)
    soma_medias = soma_medias + media

#Somar a media da turma
media_turma = soma_medias / TOTAL_ALUNOS
    

###---------- Exibir os momes dos quatro alunos e a média calculada ----------###

print("-" * 50)
print(f"{'RESULTADO':^50}")
print("-" * 50)
print(f"{'NOME':<20}{'MéDIA':<20}{'SITUAÇÃO'}")

for i in range(len(nomes)):
    print(f"{nomes[i]:<20}{medias[i]:.1f}{situacoes[i]:>25}")
    if medias[i] > media_turma:
        alunos_acima_media = alunos_acima_media + 1


print("-" * 50)
print(f"Média da turma: {media_turma:.1f}")
print(f"Total de alunos acima da média: {alunos_acima_media}")

