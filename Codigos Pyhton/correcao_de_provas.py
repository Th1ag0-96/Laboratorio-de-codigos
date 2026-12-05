### Exercício prático nº2 feito no VisuAlg reescrito em Python
### Curso de Algoritmo e lógica de programação
### Aula 14: Vetores

### listas

gabaritos = []
nomes = []
notas= []

### Funções ###

def validar_entrada(mensagem1):
    while True:
        resp = input(mensagem1).lower() .strip()
        if resp in ["a","b","c","d","e"]:
            return resp
        print("Digite apenas as alternativas existentes ('a','b','c','d' ou 'e')")
        

def cadastrar_gabarito(lista):
    print("\n --- GABARITO ---")
    for i in range(1,6):
        resposta = validar_entrada(f"Questão {i} | Gabarito: ")
        lista.append(resposta)

def cadastrar_prova(lista_nomes,lista_notas, gabarito):
    print("\n --- CARTÃO RESPOSTA ---")
    for i in range(1,4):
        nome = input(f"Nome aluno {i}: ")
        lista_nomes.append(nome)
        
        notas = 0
        for questoes in range(1,6):
            resposta_aluno = validar_entrada(f"Questão {questoes} | Aluno {nome}: ")
            if resposta_aluno == gabaritos[questoes -1]:
                notas += 2.0
        lista_notas.append(notas)


### Programa principal ###  
cadastrar_gabarito(gabaritos)
cadastrar_prova(nomes, notas, gabaritos)

print(gabaritos)
print("\n--- RESULTADO ---")
for i in range(len(nomes)):
    print(f"{nomes[i]}:{notas[i]}")

soma = 0
for nota in notas:
    soma += nota

media = soma / len(notas)

print(f"Media da turma {media}")

