print("-" *20)
print(" ESCOLINHA LOKA ")
print("-" *20)

NumAlunos = int(input("Quantos alunos tem na turma: "))
contador = 1
Notamax = 0

while contador <= NumAlunos:
    print("-" *20)
    print("Aluno ", contador)
    nome = input("Nome do aluno: ")
    nota = float(input("Nota: "))
    if nota >= Notamax:
        Notamax = nota
        MlhrAluno = nome
    contador = contador + 1

print("-" *20)
print(" RESULTADO ")
print("-" *20)
print("O aluno ", MlhrAluno,"teve o melhor desempenho com a nota ",Notamax)
