#Fazer um algoritmo que mostre se um numero é PAR ou IMPAR
print("===== É PAR OU IMPAR? =====")

print("Digite um numero:")
num1 = int(input())
print("Digite outro numero:")
num2 = int(input())

print("===== RESULTADO =====")

if num1 % 2 == 0 and num2 % 2 == 0:
    print("Ambos numeros são pares")
elif num1 % 2 == 1 and num2 % 2 == 1:
    print("Ambos numeros são impares")
    
if num1 % 2 == 1 and num2 % 2 == 0:
    print("O numero",num1,"é IMPAR e o numero",num2,"é PAR")
elif num1 % 2 == 0 and num2 % 2 == 1:
    print("O numero",num1,"é PAR e o numero",num2,"é IMPAR")

print("=====================")
