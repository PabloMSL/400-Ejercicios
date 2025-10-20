Mozuca_rango = 5
Mozuca1_suma_alt = 0

# Ciclo for para sumar (1 - 2 + 3 - 4 + 5)
print("Ejercicio 61: Suma Alternada")
for Mozuca2_i in range(1, Mozuca_rango + 1):
    if Mozuca2_i % 2 != 0:
        Mozuca1_suma_alt += Mozuca2_i
    else:
        Mozuca1_suma_alt -= Mozuca2_i
print(f"Suma alternada Mozuca: {Mozuca1_suma_alt}") # Resultado: 3
