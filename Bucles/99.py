Mozuca_palabras_largas = ["sol", "mercurio", "venus", "marte"]
Mozuca1_long_min = 4
Mozuca2_frase_larga = ""

# Ciclo for para concatenar solo palabras con longitud > 4
print("\nEjercicio 99: Concatenar Palabras Largas")
for Mozuca3_pal in Mozuca_palabras_largas:
    if len(Mozuca3_pal) > Mozuca1_long_min:
        Mozuca2_frase_larga += Mozuca3_pal + " "

print(f"Frase resultante Mozuca: '{Mozuca2_frase_larga.strip()}'")
