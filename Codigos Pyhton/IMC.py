def info ():
    peso = float(input("Informe o peso: "))
    altura = float(input("Informe a altura: "))
    return peso,altura

def calc_imc (peso,altura):
    calc = peso / (altura **2)
    return calc

p,a = info()
IMC = round(calc_imc(p,a),2)

print("IMC: ",IMC, "| Faixa: ", end="")

if IMC < 18.5:
    print("Abaixo do peso")
elif IMC < 25:
    print("Peso ideal")
elif IMC < 29.9:
    print("Sobrepeso")
else:
    print("Obesidade")

