Mozuca_centro = 4
Mozuca1_simbolo = "*"

# Ciclo for anidado para la parte superior de un diamante/pirámide
print("\nEjercicio 65: Pirámide (Parte Superior)")
for Mozuca2_i in range(1, Mozuca_centro):
    Mozuca3_espacios = " " * (Mozuca_centro - Mozuca2_i)
    Mozuca4_caracteres = Mozuca1_simbolo * (2 * Mozuca2_i - 1)
    print(Mozuca3_espacios + Mozuca4_caracteres)