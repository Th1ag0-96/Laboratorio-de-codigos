#criar uma algoritimo que me diga quantas horas equivalem a quantos dias, horas, meses e anos
print("===== CALCULANDO O TEMPO RESTANTE =====")

while True:
    try:
        horas_totais = int(input("Informe a quantidade de horas: "))
        if horas_totais < 0:
            print("Digite um valor valido")
        else:
            break
    except ValueError:
        print("Digite um valor valido")
        

dias_totais = horas_totais // 24
horas_restantes = horas_totais % 24
meses_totais = dias_totais // 30
dias_restantes = dias_totais % 30
anos = meses_totais // 12
meses_restantes = meses_totais % 12

print("-------------------------------------")

print(horas_totais,"horas equivalem a: ")
print("DIAS: ",dias_restantes)
print("HORAS: ",horas_restantes)
print("MESES: ", meses_restantes)
print("ANOS: ",anos)

print("-------------------------------------")
