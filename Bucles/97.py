Mozuca_rango = 6
Mozuca1_lista_bool = []

# Ciclo for para generar una lista de booleanos (True/False alternados)
print("\nEjercicio 97: Lista de Booleanos Alternados")
for Mozuca2_i in range(Mozuca_rango):
    if Mozuca2_i % 2 == 0:
        Mozuca1_lista_bool.append(True)
    else:
        Mozuca1_lista_bool.append(False)
print(f"Lista booleana Mozuca: {Mozuca1_lista_bool}")