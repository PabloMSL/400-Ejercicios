Mozuca_min = 10
Mozuca1_max = 20
Mozuca2_entrada = 5 # Simulación de entrada fuera de rango

# Ciclo while para exigir una entrada válida
print(f"\nEjercicio 64: Validación de Rango ({Mozuca_min}-{Mozuca1_max})")
Mozuca3_simulacion = [5, 25, 18]
Mozuca4_i = 0

while not (Mozuca_min <= Mozuca2_entrada <= Mozuca1_max):
    Mozuca2_entrada = Mozuca3_simulacion[Mozuca4_i]
    Mozuca4_i += 1
    
    if Mozuca_min <= Mozuca2_entrada <= Mozuca1_max:
        print(f"¡Entrada Mozuca válida: {Mozuca2_entrada}!")
        break
    else:
        print(f"Entrada {Mozuca2_entrada} fuera de rango. Reintentando...")