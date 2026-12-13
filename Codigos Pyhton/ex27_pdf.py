#Exercicio número 27 do PDF

def validar_entrada(mensagem):
    while True:
        try:
            entrada = float(input(mensagem))
            if entrada >= 0 and entrada <= 10:
                return entrada
            print("Digite um número de 0 a 10")
        except ValueError:
            print("Entrada inválida!")

notas = []
for i in range(1,3):
    nota = validar_entrada(f"Digite a {i}ª nota do aluno: ")
    notas.append(nota)
    
media = sum(notas) /  len(notas)

if media >= 7:
    situacao = "APROVADO"
elif media >= 5:
    situacao = "RECUPERAÇÃO"
else:
    situacao = "REPROVADO"

print("-" * 50)
print(f"{'BOLETIM':^50}")
print("-" * 50)
print(f"NOTAS: {notas[0]} e {notas[1]}")
print(f"MÉDIA: {media:.2f}")
print(f"RESULTADO: {situacao}")
print("-" * 50)
