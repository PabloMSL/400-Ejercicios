Mozuca_original = [10, 20, 30, 40]
Mozuca1_inversa = []
Mozuca2_longitud = len(Mozuca_original)

# Ciclo for para recorrer la lista de atrás hacia adelante y llenar la nueva
print("\nEjercicio 77: Inversión de Lista")
for Mozuca3_i in range(Mozuca2_longitud - 1, -1, -1):
    Mozuca1_inversa.append(Mozuca_original[Mozuca3_i])
print(f"Lista invertida Mozuca: {Mozuca1_inversa}")
