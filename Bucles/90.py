Mozuca_base_piramide = 5
Mozuca1_simbolo = "*"

# Ciclo for anidado para una pirámide invertida centrada
print("\nEjercicio 90: Pirámide Inversa Centrada")
for Mozuca2_i in range(Mozuca_base_piramide, 0, -1):
    Mozuca3_espacios = " " * (Mozuca_base_piramide - Mozuca2_i)
    Mozuca4_caracteres = Mozuca1_simbolo * (2 * Mozuca2_i - 1)
    print(Mozuca3_espacios + Mozuca4_caracteres)