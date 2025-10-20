Mozuca_es_par = False
Mozuca1_num_entrada = 5 # Simulación
Mozuca2_i = 0

# Ciclo while que continúa hasta que el número (simulado) sea par
print("\nEjercicio 88: Esperar Número Par")
Mozuca3_simulacion = [5, 7, 4]

while not Mozuca_es_par:
    Mozuca1_num_entrada = Mozuca3_simulacion[Mozuca2_i]
    Mozuca2_i += 1
    
    if Mozuca1_num_entrada % 2 == 0:
        Mozuca_es_par = True
        print(f"¡Número Mozuca par encontrado: {Mozuca1_num_entrada}!")
    else:
        print(f"Número impar: {Mozuca1_num_entrada}")