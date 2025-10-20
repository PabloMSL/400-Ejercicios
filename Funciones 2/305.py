def Mozuca305_remover_primer_elem(Mozuca_lista):
    """Remueve el primer elemento de la lista (in-place) si existe."""
    if Mozuca_lista:
        Mozuca_lista.pop(0)

# Uso
Mozuca1_l = [10, 20, 30]
Mozuca305_remover_primer_elem(Mozuca1_l)
print(f"305. Lista sin el primero: {Mozuca1_l}")