# EXERCICIO DO PDF Nº 24

def ler_km():
    while True:
        try:
            km = float(input("Distancia a percorrer: "))
            if km >= 0:
                return km
            print("digite um número maior ou igual a ZERO")
        except ValueError:
            print("Entrada inválida!")

km = ler_km()

if km <= 200:
    preco_por_km = 0.50
else:
    preco_por_km = 0.45

total_a_pagar = km * preco_por_km

print(f"CUSTO DA VIAGEM: R${total_a_pagar:.2f}")
