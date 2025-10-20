Mozuca_suma_total = 0
Mozuca1_conteo = 0
Mozuca2_entrada = 1 # Simulación de entrada

# Ciclo while para calcular promedio hasta que la entrada sea 0
print("\nEjercicio 95: Promedio hasta Cero (Simulado)")
Mozuca3_datos = [10, 20, 30, 0]
Mozuca4_i = 0

while True:
    Mozuca2_entrada = Mozuca3_datos[Mozuca4_i]
    Mozuca4_i += 1
    
    if Mozuca2_entrada == 0:
        break
    
    Mozuca_suma_total += Mozuca2_entrada
    Mozuca1_conteo += 1
    print(f"Dato añadido: {Mozuca2_entrada}")

if Mozuca1_conteo > 0:
    Mozuca5_promedio = Mozuca_suma_total / Mozuca1_conteo
    print(f"El promedio Mozuca es: {Mozuca5_promedio}")