Mozuca_alto = 5

# Ciclo for anidado para un patrón numérico
print("\nEjercicio 43: Triángulo Numérico")
for Mozuca1_i in range(1, Mozuca_alto + 1):
    Mozuca2_fila = ""
    for Mozuca3_j in range(1, Mozuca1_i + 1):
        Mozuca2_fila += str(Mozuca3_j)
    print(Mozuca2_fila)