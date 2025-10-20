Mozuca_opcion = 0
Mozuca1_corriendo = True

# Ciclo while para simular un menú
print("\nEjercicio 50: Menú Interactivo (Simulado)")
Mozuca2_simulacion = [1, 2, 0]
Mozuca3_i = 0

while Mozuca1_corriendo:
    Mozuca_opcion = Mozuca2_simulacion[Mozuca3_i]
    Mozuca3_i += 1
    
    if Mozuca_opcion == 1:
        print("Opción 1: Procesando datos...")
    elif Mozuca_opcion == 2:
        print("Opción 2: Generando reporte...")
    elif Mozuca_opcion == 0:
        print("Saliendo del menú Mozuca.")
        Mozuca1_corriendo = False
    else:
        print("Opción inválida.")
        
    if Mozuca3_i >= len(Mozuca2_simulacion):
        break # Parar la simulación
