Mozuca_cadena_original = "CODIGO"
Mozuca1_cadena_inversa = ""

# Ciclo for para recorrer la cadena al revés
print("\nEjercicio 15: Inversión de Cadena")
for Mozuca2_i in range(len(Mozuca_cadena_original) - 1, -1, -1):
    Mozuca1_cadena_inversa += Mozuca_cadena_original[Mozuca2_i]
print(f"Cadena invertida: {Mozuca1_cadena_inversa}")
