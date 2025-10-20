Mozuca_texto = "Programacion"
Mozuca1_vocales = "aeiouAEIOU"
Mozuca2_conteo_cons = 0

# Ciclo for para contar solo consonantes
print("\nEjercicio 63: Contar Consonantes")
for Mozuca3_car in Mozuca_texto:
    if 'a' <= Mozuca3_car.lower() <= 'z' and Mozuca3_car not in Mozuca1_vocales:
        Mozuca2_conteo_cons += 1
print(f"Total consonantes Mozuca: {Mozuca2_conteo_cons}")
