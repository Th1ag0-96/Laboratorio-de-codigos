### Testando a função dicionario ###
## Desafio proposto pelo Claude IA ###

loja = {
    "espada":100,
    "escudo":80,
    "poção":30
    }

print("========== LOJA ==========")

for item, preco in loja.items():
     print(f"{item} custa {preco} moedas")
print("-" *29)

item = input("Digite o item que deseja: ").lower().strip()

if item in loja:
    print(f"Custo: {loja[item]} moedas")
else:
    print("Item não encontrado")

print("=" *29)
