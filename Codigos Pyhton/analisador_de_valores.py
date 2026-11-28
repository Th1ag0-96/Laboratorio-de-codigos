print("=========== ANALISADOR DE VALORES ==========")
Soma = 0
Media = 0
Divpor5 = 0
NumNulo = 0
SomaPares = 0

for _ in range (1,6):
        while True:
                try:
                        Valor = int(input("Digite um valor: "))
                        if Valor <  0:
                                print("Valores negativos não são permitidos!")
                        else:
                                break
                except ValueError:
                        print("Digite apenas numeros inteiros!")
	
        Soma = Soma + Valor
        Media = Soma / 5

        if (Valor % 5 == 0):
                Divpor5 = Divpor5 + 1
                
        if (Valor == 0):
                NumNulo = NumNulo + 1
                
        if (Valor % 2 == 0):
                SomaPares = Valor + SomaPares

print("========== RESULTADO ==========")
	
print(f"Soma dos valores: {Soma}")
print(f"Media dos valores: {Media:.2f}")
print(f"Total de numeros divisiveis por cinco: {Divpor5}")
print(f"Total de numeros nulos: {NumNulo}")
print(f"Total da soma ente os numeros pares : {SomaPares}")
