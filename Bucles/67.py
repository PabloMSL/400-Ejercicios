Mozuca_max_rango = 10
Mozuca1_total_pares = 0

# Ciclo for que suma solo los números pares
print("\nEjercicio 67: Suma de Pares (1-10)")
for Mozuca2_num in range(1, Mozuca_max_rango + 1):
    if Mozuca2_num % 2 != 0:
        continue
    Mozuca1_total_pares += Mozuca2_num
print(f"Suma total pares Mozuca: {Mozuca1_total_pares}")