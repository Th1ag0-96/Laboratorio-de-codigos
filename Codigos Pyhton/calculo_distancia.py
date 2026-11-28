#Algoritmo que calcule a distancia de metros para KM,HM,DAM,DM,CM e MM
print("=================================================")
print("             CALCULO DE DISTANCIA ")
print("=================================================")

while True:
    try:
        print("Digite um distancia em metros (M):")
        metro = float(input())
        break
    except ValueError:
        print("Digite apenas numeros sem espaçamentos")

KM = metro / 1000
HM = metro / 100
DAM = metro / 10
DM = metro * 10
CM = metro * 100
MM = metro * 1000

print("-------------------------------------------------")
print(metro,"M (metros) equivale a",KM,"KM (quilometros)")
print("-------------------------------------------------")
print(metro,"M (metros) equivale a",HM,"HM (hectometros)")
print("-------------------------------------------------")
print(metro,"M (metros) equivale a",DAM,"DAM (decametros)")
print("-------------------------------------------------")
print(metro,"M (metros) equivale a",DM,"DM (decimetros)")
print("-------------------------------------------------")
print(metro,"M (metros) equivale a",CM,"CM (centimetros)")
print("-------------------------------------------------")
print(metro,"M (metros) equivale a",MM,"MM (milimetros)")
print("-------------------------------------------------")
