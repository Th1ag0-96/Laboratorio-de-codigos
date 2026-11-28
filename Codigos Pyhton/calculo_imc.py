print("===== CALCULANDO SUA MASSA CORPORAL (IMC) =====")

peso = float(input("Digite seu peso (KG): "))
altura = float(input("Digite sua altura (M): "))

IMC = peso /(altura**2)

print("===== RESULTADO =====")

print("Sua  massa corporea é de: ", round(IMC,2))

if IMC < 18.5:
    print("Voce esta abaixo do peso!")
elif IMC < 25:
    print("você esta no peso ideal!")
else:
    print("Voce ta acima do peso!")

print("=====================")
