Mozuca_palabras = ["sol", "luna", "estrella", "mar"]
Mozuca1_longitud_min = 4

# Ciclo for para imprimir solo palabras largas
print("\nEjercicio 27: Filtrar Palabras Cortas")
for Mozuca2_palabra in Mozuca_palabras:
    if len(Mozuca2_palabra) < Mozuca1_longitud_min:
        continue
    print(f"Palabra larga Mozuca: {Mozuca2_palabra}")
