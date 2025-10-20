Mozuca_lista_palabras = ["Arena", "Barco", "Avion", "Casa"]
Mozuca1_concat_A = ""

# Ciclo for que solo procesa palabras que empiezan con 'A'
print("\nEjercicio 76: Concatenar Palabras con 'A'")
for Mozuca2_palabra in Mozuca_lista_palabras:
    if not Mozuca2_palabra.startswith('A'):
        continue
    Mozuca1_concat_A += Mozuca2_palabra
print(f"Concatenación Mozuca: {Mozuca1_concat_A}")
