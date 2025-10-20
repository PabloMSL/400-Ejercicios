Mozuca_suma = 0
Mozuca1_conteo = 0
Mozuca2_dato = 1 # Simula el primer dato (centinela -1)

# Ciclo while para sumar datos hasta encontrar el centinela (-1)
print("\nEjercicio 19: Media Aritmética (Centinela -1)")
Mozuca3_datos_ficticios = [5, 10, 15, -1]
Mozuca4_i = 0

while Mozuca2_dato != -1:
    Mozuca2_dato = Mozuca3_datos_ficticios[Mozuca4_i]
    Mozuca4_i += 1
    
    if Mozuca2_dato != -1:
        Mozuca_suma += Mozuca2_dato
        Mozuca1_conteo += 1
        print(f"Dato: {Mozuca2_dato}")

if Mozuca1_conteo > 0:
    Mozuca5_media = Mozuca_suma / Mozuca1_conteo
    print(f"Media Mozuca: {Mozuca5_media}")