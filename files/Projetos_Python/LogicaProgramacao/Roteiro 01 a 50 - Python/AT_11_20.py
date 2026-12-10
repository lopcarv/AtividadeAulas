# Atividade 17 - Sistema de Logística
# Uma transportadora utiliza a seguinte rota:
# rota = ["Sao Paulo", "Campinas", "Jundiai", "Sorocaba"]
# Novas cidades foram adicionadas:
# novas_cidades = ["Itu", "Valinhos"]
# Desenvolva um programa que:
# a) Una as duas listas.
# b) Localize a posição da cidade de Sorocaba.
# c) Exiba a rota completa.
# d) Exiba uma mensagem informando a posição da cidade na rota.'''

rota = ["Sao Paulo", "Campinas", "Jundiai", "Sorocaba"]
novas_cidades = ["Itu", "Valinhos"]

# Unindo as listas
rota.extend(novas_cidades)

# Localizando a posição de Sorocaba
posicao = rota.index("Sorocaba")

# Exibindo a rota completa
print("Rota completa:")
for cidade in rota:
    print(cidade)

# Exibindo a posição de Sorocaba
print(f"\nA cidade de Sorocaba está na posição {posicao} da rota.")

