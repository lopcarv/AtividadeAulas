faturamento = 50000
percentual_bonus = 0.10

bonus = faturamento * percentual_bonus
faturamento_final = faturamento - bonus

print(f"Bônus: R$ {bonus:.2f}")
print(f"Faturamento após bônus: R$ {faturamento_final:.2f}")
