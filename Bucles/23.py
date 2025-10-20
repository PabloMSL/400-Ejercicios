Mozuca_datos = [5, 12, 3, 18, 9, 25]
Mozuca1_umbral = 10
Mozuca2_conteo_mayores = 0

# Ciclo for para contar elementos que superan el umbral
print("\nEjercicio 23: Contar Mayores que 10")
for Mozuca3_valor in Mozuca_datos:
    if Mozuca3_valor > Mozuca1_umbral:
        Mozuca2_conteo_mayores += 1
        print(f"Mayor encontrado: {Mozuca3_valor}")
print(f"Total Mozuca: {Mozuca2_conteo_mayores}")