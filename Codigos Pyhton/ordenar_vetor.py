### Ordenar vetor ###
# Aula prática feita no VisuAlg, reescrito em Python

valores = []

### Pede 4 valores para o usuario digitar

for i in range(4):
    valor = float(input("Digite um valor: ").replace(",","."))
    valores.append(valor)
print()

### Mostra o números na ordem que o usuario digitou
print("Números digitados de forma aleatoria ou não:")
for i in range(len(valores)):
    if i < len(valores) - 1:
        print(f"{valores[i]:g}", end = ",")
    else:
        print(f"{valores[i]:g}", end = "")

for i in range(len(valores) -1):
    for j in range (i +1,len(valores)):
        if valores[i] > valores[j]:
            aux = valores[i]
            valores[i] = valores[j]
            valores[j] = aux

print()
print("Números ordenados em sequencia:")
for i in range(len(valores)):
    if i < len(valores) - 1:
        print(f"{valores[i]:g}",end = ",")
    else:
        print(f"{valores[i]:g}",end = "")
