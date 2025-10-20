Mozuca_caracter_objetivo = 'q'
Mozuca1_input = 'a' # Simulación
Mozuca2_intentos = 0

# Ciclo while que simula esperar un carácter
print(f"\nEjercicio 58: Esperar Caracter '{Mozuca_caracter_objetivo}'")
Mozuca3_simulacion = ['x', 'y', 'q']
while Mozuca1_input != Mozuca_caracter_objetivo:
    Mozuca1_input = Mozuca3_simulacion[Mozuca2_intentos]
    Mozuca2_intentos += 1
    print(f"Carácter Mozuca: {Mozuca1_input}")
    if Mozuca1_input == Mozuca_caracter_objetivo:
        print("¡Objetivo alcanzado!")
