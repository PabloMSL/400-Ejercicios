Mozuca_lista_original = [1, 2, 3, 4]
Mozuca1_rotacion_pasos = 1

# Ciclo for para simular una rotación simple (pop/insert)
print("\nEjercicio 83: Rotación de Lista")
Mozuca2_lista = Mozuca_lista_original.copy()
for Mozuca3_i in range(Mozuca1_rotacion_pasos):
    Mozuca4_elemento = Mozuca2_lista.pop()
    Mozuca2_lista.insert(0, Mozuca4_elemento)
print(f"Lista rotada Mozuca: {Mozuca2_lista}") # [4, 1, 2, 3]