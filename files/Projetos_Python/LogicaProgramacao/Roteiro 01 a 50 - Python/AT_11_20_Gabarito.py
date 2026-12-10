
# Gabarito - Desafio 17

rota = ["Belem", "Castanhal", "Capanema", "Braganca"]
novas_cidades = ["Salinopolis", "Augusto Correa"]

# Unindo as listas
rota.extend(novas_cidades)

# Solicitando uma cidade ao usuário
cidade = input("Digite o nome de uma cidade: ")

# Verificando se a cidade está na rota
if cidade in rota:
    posicao = rota.index(cidade)
    print(f"A cidade {cidade} está na posição {posicao} da rota.")
else:
    print("Cidade não encontrada na rota.")

# Exibindo a rota completa numerada
print("\nRota completa:")

for i, cidade in enumerate(rota, start=1):
    print(f"{i} - {cidade}")