cigar = int(input("Informe a quantidade de cigarros que você fuma por dia: "))
anosFum = int(input("Informe a quantos anos você fuma: "))

total_cigarros = cigar * anosFum *365
horas_perdidas = total_cigarros * 10 / 60
dias_perdidos = horas_perdidas / 24

print(f"Total de dias de vida perdidos: {round(dias_perdidos)}")
