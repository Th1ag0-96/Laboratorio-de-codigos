### Testando a função dicionario ###
## Desafio proposto pelo Claude IA ###

jogador = {
    "nome": "Thiago",
    "pontos": 0,
    "vidas": 3
    }
###==================================###
print(jogador.get("arma", "sem arma"))
if "arma" in jogador:
    print(jogador["arma"])
else:
    print("Essa chave não existe")
print("=" *39)
