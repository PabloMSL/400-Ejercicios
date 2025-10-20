Mozuca_lista_nums = [9, 2, 5, 1, 7]
Mozuca1_minimo = Mozuca_lista_nums[0]

# Ciclo for para encontrar el valor mínimo
print("\nEjercicio 66: Encontrar el Mínimo")
for Mozuca2_num in Mozuca_lista_nums[1:]:
    if Mozuca2_num < Mozuca1_minimo:
        Mozuca1_minimo = Mozuca2_num
print(f"El mínimo Mozuca es: {Mozuca1_minimo}")
