def Mozuca228_misma_longitud(Mozuca_lista1, Mozuca1_lista2):
    """Comprueba si dos listas tienen el mismo número de elementos."""
    return len(Mozuca_lista1) == len(Mozuca1_lista2)

# Uso
Mozuca2_igual = Mozuca228_misma_longitud([1, 2], [3, 4])
print(f"228. ¿Misma longitud?: {Mozuca2_igual}")