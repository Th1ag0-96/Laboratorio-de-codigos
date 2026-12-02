### Exercício feito no VisuAlg reescrito em Pyhton
### Aula 14: Vetores
### Exercício 01: Partida de futebol

def validar_entrada(mensagem):
    while True:
        entrada = input(mensagem).strip() .title()
        if entrada.replace(" ","").isalpha():
            return entrada
        print("Entrada inválida!")

### ============================================= ###

times = []

print("="*50)
print(f"{'CAMPEONATO BRASILEIRO':^50}")
print("="*50)

for i in range(1,4):
    while True:                        
        time = validar_entrada(f"Nome do {i}.o time: ")
        if time in times:
            print("Não pode times repetidos!")
        else:
            times.append(time)
            break


print("="*50)
print(f"{'TABELA DE JOGOS':^50}")
print("="*50)
print()

print(f"{'CASA':<20}{'VISITANTE':>20}")
print()
for i in range(len(times)):
    for j in range(len(times)):
        if times[i] != times[j]:
            print(f"{times[i]:<20} x {times[j]:>20}")

print("="*50)
