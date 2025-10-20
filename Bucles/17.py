Mozuca_rango_max = 30
Mozuca1_multiplo = 5

# Ciclo for para imprimir solo los múltiplos de 5
print("\nEjercicio 17: Múltiplos de 5")
for Mozuca2_num in range(1, Mozuca_rango_max + 1):
    if Mozuca2_num % Mozuca1_multiplo != 0:
        continue
    print(f"Múltiplo de 5: {Mozuca2_num}")