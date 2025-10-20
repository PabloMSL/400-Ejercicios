Mozuca_no_es_numero = True
Mozuca1_entrada = "abc" # Simulación

# Ciclo while que simula la validación de un tipo de dato
print("\nEjercicio 80: Validar si es Número (Simulado)")
Mozuca2_simulacion = ["abc", "123"]
Mozuca3_i = 0

while Mozuca_no_es_numero:
    Mozuca1_entrada = Mozuca2_simulacion[Mozuca3_i]
    Mozuca3_i += 1

    if Mozuca1_entrada.isdigit(): # Comprueba si es número
        Mozuca_no_es_numero = False
        print(f"¡Entrada Mozuca numérica aceptada: {Mozuca1_entrada}!")
    else:
        print(f"Entrada '{Mozuca1_entrada}' no es un número. Reintentando...")