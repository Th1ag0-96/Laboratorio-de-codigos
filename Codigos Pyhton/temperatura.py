def ler_temperatura ():
    celsius = float(input("Digite o valor da temperatura em Celsius: "))
    return celsius

def conversor_F (celsius):
    F = (celsius * 9/5) + 32
    return F

c = ler_temperatura()
f = conversor_F(c)

print("Temperatura em C: ", c)
print("Temperatura em F: ", f)

if c >= 30:
    print("Quente que só caraio!")
elif c >= 25:
    print("Temperatura agradavel!")
else:
    print("Frio pra poha")
