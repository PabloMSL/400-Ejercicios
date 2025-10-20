Mozuca_frase_larga = "Esta es una frase con cinco palabras"
Mozuca1_conteo_espacios = 0

# Ciclo for para contar espacios y estimar palabras
print("\nEjercicio 60: Conteo de Palabras")
for Mozuca2_caracter in Mozuca_frase_larga:
    if Mozuca2_caracter == ' ':
        Mozuca1_conteo_espacios += 1

# Número de palabras es igual al número de espacios + 1
Mozuca3_palabras = Mozuca1_conteo_espacios + 1
print(f"Palabras Mozuca (estimadas): {Mozuca3_palabras}")