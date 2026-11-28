print("--------------- ESCOLINHA DO BARULHO ---------------")
NumAlunos = int(input("Quantos alunos ha na classe: "))
MlhrNota = float()
MlhrAluno = ("")

if NumAlunos <= 0:
    print("Não ha alunos alunos nessa classe?")
else:
    for contador in range (NumAlunos):
        print("-"*52)
        print("Aluno",contador +1)
        nome = input("Nome: ")
        nota = float(input("Nota: "))
        if nota > MlhrNota:
            MlhrNota = nota
            MlhrAluno = nome
        elif MlhrNota == nota:
            if MlhrAluno == "":
                MlhrAluno = nome
            else:
                MlhrAluno = MlhrAluno + " e " + nome

    if MlhrNota > 0:
        print("")
        print("-------------------- RESULTADO --------------------")
        print("O melhor desempenho foi de",MlhrAluno,"com a nota", MlhrNota)
    else:
        print("")
        print("-------------------- RESULTADO --------------------")
        print("O(s) aluno(s)",MlhrAluno,"tiraram",MlhrNota)
   
    
